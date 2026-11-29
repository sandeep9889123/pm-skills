#!/usr/bin/env python3
"""consulting-public-data: a zero-dependency MCP server for free public data.

Part of the pm-strategy-consulting plugin (pm-skills repository, MIT licence).

Sources (all free, no API key):
  * World Bank World Development Indicators API
  * IMF DataMapper API (World Economic Outlook and related series)
  * SEC EDGAR (company tickers, submissions, XBRL company concepts and frames)
    SEC fair-access policy requires a User-Agent with a contact name and email.
    Set PM_SKILLS_SEC_CONTACT (or SEC_USER_AGENT), for example
    "Jane Doe jane@example.com". Without it the SEC tools return an error.

Run modes:
  python3 public_data_mcp.py                 # MCP server over stdio (JSON-RPC 2.0, one message per line)
  python3 public_data_mcp.py list            # print tool names and descriptions
  python3 public_data_mcp.py call TOOL JSON  # call one tool from the command line

Only the Python standard library is used. Python 3.9 or later.

Reliability rules enforced here:
  * Every result carries the source, request URL and retrieval timestamp.
  * Failures are reported as errors that say "coverage incomplete / UNKNOWN".
    The server never substitutes remembered or default values for missing data.
"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

SERVER_NAME = "consulting-public-data"
SERVER_VERSION = "2.4.0"
SUPPORTED_PROTOCOL_VERSIONS = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"]
LATEST_PROTOCOL_VERSION = SUPPORTED_PROTOCOL_VERSIONS[0]

WORLD_BANK_BASE = "https://api.worldbank.org/v2"
IMF_BASE = "https://www.imf.org/external/datamapper/api/v1"
SEC_WWW = "https://www.sec.gov"
SEC_DATA = "https://data.sec.gov"

# Some public APIs sit behind web firewalls that reject unfamiliar agents; a descriptive
# agent with a project URL is accepted by the World Bank and IMF endpoints.
DEFAULT_USER_AGENT = "pm-skills %s/%s (+https://github.com/sandeep9889123/pm-skills)" % (SERVER_NAME, SERVER_VERSION)
HTTP_TIMEOUT_SECONDS = 45
MAX_ROWS = 500
SEC_MIN_INTERVAL_SECONDS = 0.15

_CACHE = {}
_LAST_SEC_CALL = [0.0]

_CODE_RE = re.compile(r"^[A-Za-z0-9]{2,3}$")
_INDICATOR_RE = re.compile(r"^[A-Za-z0-9._]{1,80}$")
_CONCEPT_RE = re.compile(r"^[A-Za-z0-9_]{1,200}$")
_TAXONOMY_RE = re.compile(r"^[a-z0-9-]{2,20}$")
_UNIT_RE = re.compile(r"^[A-Za-z0-9-]{1,40}$")
_FRAME_RE = re.compile(r"^CY\d{4}(Q[1-4])?I?$")


class ToolError(Exception):
    """A tool failure reported back to the model as isError content."""


# --------------------------------------------------------------------------- helpers

def _now_iso():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _log(message):
    sys.stderr.write("[%s] %s\n" % (SERVER_NAME, message))
    sys.stderr.flush()


def _http_get_json(url, headers=None):
    """GET a URL and parse JSON. Raises ToolError with a fail-closed message."""
    request = urllib.request.Request(url, headers=headers or {"User-Agent": DEFAULT_USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=HTTP_TIMEOUT_SECONDS) as response:
            raw = response.read()
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            raise ToolError("Not found (HTTP 404) at %s. Check the code or concept name. Coverage incomplete / UNKNOWN." % url)
        if exc.code == 403:
            raise ToolError("Access refused (HTTP 403) at %s. The source may be blocking this client or, for SEC, the contact User-Agent is missing or rejected. Coverage incomplete / UNKNOWN." % url)
        raise ToolError("HTTP %s retrieving %s. Coverage incomplete / UNKNOWN." % (exc.code, url))
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise ToolError("Network error retrieving %s (%s). Coverage incomplete / UNKNOWN." % (url, exc))
    try:
        return json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ToolError("Response from %s was not valid JSON. Coverage incomplete / UNKNOWN." % url)


def _envelope(tool, source, url, data, notes=None):
    return {
        "tool": tool,
        "source": source,
        "url": url,
        "retrieved_at": _now_iso(),
        "evidence_note": (
            "Values are as published by the source for the stated series, entity and period. "
            "Record the series or concept code and retrieval date. Check the series definition "
            "before treating a value as FACT for a differently defined metric."
        ),
        "data": data,
        "notes": notes or [],
    }


def _as_list(value, name):
    if value is None:
        return []
    if isinstance(value, str):
        items = [v.strip() for v in re.split(r"[;,\s]+", value) if v.strip()]
    elif isinstance(value, list):
        items = [str(v).strip() for v in value if str(v).strip()]
    else:
        raise ToolError("'%s' must be a list of codes or a comma-separated string." % name)
    return items


def _int_or_none(value, name):
    if value is None or value == "":
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        raise ToolError("'%s' must be an integer." % name)


def _year_bounds(args):
    start = _int_or_none(args.get("start_year"), "start_year")
    end = _int_or_none(args.get("end_year"), "end_year")
    for label, year in (("start_year", start), ("end_year", end)):
        if year is not None and not (1900 <= year <= 2100):
            raise ToolError("'%s' must be between 1900 and 2100." % label)
    if start is not None and end is not None and start > end:
        raise ToolError("start_year must not be after end_year.")
    return start, end


def _limit(args, default, maximum):
    value = _int_or_none(args.get("limit"), "limit")
    if value is None:
        return default
    return max(1, min(value, maximum))


# --------------------------------------------------------------------------- World Bank

def worldbank_indicator(args):
    indicator = str(args.get("indicator", "")).strip()
    if not _INDICATOR_RE.match(indicator):
        raise ToolError("Provide a World Bank indicator code such as 'SP.POP.TOTL'. Use worldbank_search_indicators to find codes.")
    countries = _as_list(args.get("countries"), "countries")
    if not countries:
        raise ToolError("Provide at least one country code (ISO3 such as 'IND', or ISO2 such as 'IN'). Aggregates such as 'WLD' also work.")
    for code in countries:
        if not _CODE_RE.match(code):
            raise ToolError("Invalid country code '%s'." % code)
    start, end = _year_bounds(args)
    mrv = _int_or_none(args.get("most_recent_values"), "most_recent_values")

    query = {"format": "json", "per_page": "20000"}
    if mrv:
        query["mrv"] = str(max(1, min(mrv, 60)))
    elif start or end:
        query["date"] = "%s:%s" % (start or 1960, end or datetime.now(timezone.utc).year)
    url = "%s/country/%s/indicator/%s?%s" % (
        WORLD_BANK_BASE, ";".join(c.upper() for c in countries), indicator, urllib.parse.urlencode(query))
    payload = _http_get_json(url)

    if isinstance(payload, list) and payload and isinstance(payload[0], dict) and "message" in payload[0]:
        messages = "; ".join("%s: %s" % (m.get("key", ""), m.get("value", "")) for m in payload[0]["message"])
        raise ToolError("World Bank API error (%s). Coverage incomplete / UNKNOWN." % messages)
    if not isinstance(payload, list) or len(payload) < 2:
        raise ToolError("Unexpected World Bank response shape. Coverage incomplete / UNKNOWN.")

    meta, rows = payload[0], payload[1] or []
    observations, indicator_name = [], None
    for row in rows:
        indicator_name = indicator_name or (row.get("indicator") or {}).get("value")
        observations.append({
            "country": (row.get("country") or {}).get("value"),
            "iso3": row.get("countryiso3code"),
            "year": row.get("date"),
            "value": row.get("value"),
        })
    observations.sort(key=lambda r: (r["iso3"] or "", r["year"] or ""))
    missing = sum(1 for r in observations if r["value"] is None)
    notes = []
    if not observations:
        notes.append("No observations returned for this query. This is not proof the data does not exist; check codes and years. Coverage incomplete / UNKNOWN.")
    if missing:
        notes.append("%d observation(s) are null (not reported by the source); treat them as UNKNOWN, not zero." % missing)
    if len(observations) > MAX_ROWS:
        notes.append("Truncated to %d of %d observations." % (MAX_ROWS, len(observations)))
        observations = observations[:MAX_ROWS]
    data = {
        "indicator": indicator,
        "indicator_name": indicator_name,
        "source_last_updated": meta.get("lastupdated") if isinstance(meta, dict) else None,
        "observations": observations,
    }
    return _envelope("worldbank_indicator", "World Bank, World Development Indicators API", url, data, notes)


def _worldbank_catalog():
    if "wb_catalog" not in _CACHE:
        url = "%s/sources/2/indicators?format=json&per_page=5000" % WORLD_BANK_BASE
        payload = _http_get_json(url)
        if not isinstance(payload, list) or len(payload) < 2 or not isinstance(payload[1], list):
            raise ToolError("Could not load the World Bank indicator catalog. Coverage incomplete / UNKNOWN.")
        _CACHE["wb_catalog"] = (url, payload[1])
    return _CACHE["wb_catalog"]


def worldbank_search_indicators(args):
    query = str(args.get("query", "")).strip().lower()
    if len(query) < 2:
        raise ToolError("Provide a search query of at least two characters, for example 'internet users'.")
    limit = _limit(args, 20, 100)
    url, catalog = _worldbank_catalog()
    tokens = [t for t in re.split(r"\s+", query) if t]
    matches = []
    for item in catalog:
        haystack = ("%s %s" % (item.get("id", ""), item.get("name", ""))).lower()
        if all(t in haystack for t in tokens):
            matches.append({"id": item.get("id"), "name": item.get("name"), "unit": item.get("unit") or None})
    notes = []
    if not matches:
        notes.append("No indicator names matched every search word. Try fewer or different words. This is not proof that no relevant series exists.")
    data = {"query": query, "matches": matches[:limit], "total_matches": len(matches), "catalog": "World Development Indicators (source 2)"}
    return _envelope("worldbank_search_indicators", "World Bank, World Development Indicators catalog", url, data, notes)


# --------------------------------------------------------------------------- IMF

def _imf_catalog():
    if "imf_catalog" not in _CACHE:
        url = "%s/indicators" % IMF_BASE
        payload = _http_get_json(url)
        indicators = payload.get("indicators") if isinstance(payload, dict) else None
        if not isinstance(indicators, dict):
            raise ToolError("Could not load the IMF indicator catalog. Coverage incomplete / UNKNOWN.")
        _CACHE["imf_catalog"] = (url, indicators)
    return _CACHE["imf_catalog"]


def imf_list_indicators(args):
    query = str(args.get("query", "")).strip().lower()
    limit = _limit(args, 25, 200)
    url, catalog = _imf_catalog()
    tokens = [t for t in re.split(r"\s+", query) if t]
    matches = []
    for code, meta in catalog.items():
        meta = meta or {}
        haystack = ("%s %s %s" % (code, meta.get("label") or "", meta.get("description") or "")).lower()
        if all(t in haystack for t in tokens):
            matches.append({
                "code": code,
                "label": (meta.get("label") or "").strip(),
                "unit": meta.get("unit"),
                "dataset": meta.get("dataset"),
                "source": meta.get("source"),
            })
    data = {"query": query, "matches": matches[:limit], "total_matches": len(matches)}
    return _envelope("imf_list_indicators", "IMF DataMapper API, indicator catalog", url, data)


def imf_weo_indicator(args):
    indicator = str(args.get("indicator", "")).strip()
    if not _INDICATOR_RE.match(indicator):
        raise ToolError("Provide an IMF DataMapper indicator code such as 'NGDP_RPCH'. Use imf_list_indicators to find codes.")
    countries = [c.upper() for c in _as_list(args.get("countries"), "countries")]
    if not countries:
        raise ToolError("Provide at least one ISO3 country or group code, for example 'IND'.")
    for code in countries:
        if not _CODE_RE.match(code):
            raise ToolError("Invalid country code '%s'." % code)
    start, end = _year_bounds(args)

    url = "%s/%s" % (IMF_BASE, urllib.parse.quote(indicator))
    payload = _http_get_json(url)
    values = (payload.get("values") or {}).get(indicator) if isinstance(payload, dict) else None
    if not isinstance(values, dict):
        raise ToolError("IMF returned no values for indicator '%s'. Check the code with imf_list_indicators. Coverage incomplete / UNKNOWN." % indicator)

    meta = {}
    try:
        _, catalog = _imf_catalog()
        meta = catalog.get(indicator) or {}
    except ToolError:
        meta = {}

    current_year = datetime.now(timezone.utc).year
    series, notes = [], []
    for code in countries:
        by_year = values.get(code)
        if not by_year:
            notes.append("No IMF values for '%s' in this indicator (UNKNOWN, not zero)." % code)
            continue
        for year_text, value in sorted(by_year.items()):
            try:
                year = int(year_text)
            except ValueError:
                continue
            if start is not None and year < start:
                continue
            if end is not None and year > end:
                continue
            series.append({"country": code, "year": year, "value": value, "projection": year >= current_year})
    if any(r["projection"] for r in series):
        notes.append("Rows flagged projection=true are IMF forecasts, not outturns; attribute them to the IMF vintage named in 'vintage'. Recent past years may also be IMF estimates.")
    data = {
        "indicator": indicator,
        "label": (meta.get("label") or "").strip() or None,
        "unit": meta.get("unit"),
        "vintage": meta.get("source"),
        "series": series[:MAX_ROWS],
    }
    if len(series) > MAX_ROWS:
        notes.append("Truncated to %d rows." % MAX_ROWS)
    return _envelope("imf_weo_indicator", "IMF DataMapper API", url, data, notes)


# --------------------------------------------------------------------------- SEC EDGAR

def _sec_contact():
    contact = (os.environ.get("PM_SKILLS_SEC_CONTACT") or os.environ.get("SEC_USER_AGENT") or "").strip()
    if not contact or "@" not in contact:
        raise ToolError(
            "SEC EDGAR requires a User-Agent with a contact name and email under its fair-access policy. "
            "Set PM_SKILLS_SEC_CONTACT (or SEC_USER_AGENT) to something like 'Jane Doe jane@example.com', "
            "or set the plugin's sec_contact option. SEC coverage incomplete / UNKNOWN until then.")
    return contact


def _sec_get(url):
    contact = _sec_contact()
    wait = SEC_MIN_INTERVAL_SECONDS - (time.monotonic() - _LAST_SEC_CALL[0])
    if wait > 0:
        time.sleep(wait)
    _LAST_SEC_CALL[0] = time.monotonic()
    return _http_get_json(url, headers={"User-Agent": "%s (%s/%s)" % (contact, SERVER_NAME, SERVER_VERSION)})


def _sec_tickers():
    if "sec_tickers" not in _CACHE:
        url = "%s/files/company_tickers.json" % SEC_WWW
        payload = _sec_get(url)
        if not isinstance(payload, dict):
            raise ToolError("Unexpected SEC ticker file shape. Coverage incomplete / UNKNOWN.")
        _CACHE["sec_tickers"] = (url, list(payload.values()))
    return _CACHE["sec_tickers"]


def _resolve_cik(company):
    text = str(company or "").strip()
    if not text:
        raise ToolError("Provide a company ticker, CIK number or name.")
    if text.isdigit():
        return int(text), None
    _, rows = _sec_tickers()
    upper = text.upper()
    for row in rows:
        if str(row.get("ticker", "")).upper() == upper:
            return int(row["cik_str"]), row.get("title")
    lowered = text.lower()
    hits = [r for r in rows if lowered in str(r.get("title", "")).lower()]
    if len(hits) == 1:
        return int(hits[0]["cik_str"]), hits[0].get("title")
    if not hits:
        raise ToolError("No SEC filer matched '%s'. Try the ticker or CIK. Not proof the company does not file." % text)
    names = ", ".join("%s (%s, CIK %s)" % (h.get("title"), h.get("ticker"), h.get("cik_str")) for h in hits[:8])
    raise ToolError("'%s' matched several filers: %s. Use a ticker or CIK." % (text, names))


def sec_find_company(args):
    query = str(args.get("query", "")).strip()
    if len(query) < 1:
        raise ToolError("Provide a ticker or part of a company name.")
    limit = _limit(args, 10, 50)
    url, rows = _sec_tickers()
    upper, lowered = query.upper(), query.lower()
    exact = [r for r in rows if str(r.get("ticker", "")).upper() == upper]
    partial = [r for r in rows if lowered in str(r.get("title", "")).lower() and r not in exact]
    matches = [{"cik": int(r["cik_str"]), "ticker": r.get("ticker"), "name": r.get("title")} for r in (exact + partial)[:limit]]
    notes = [] if matches else ["No match in the SEC ticker file. Companies without listed tickers may still file; search EDGAR full text if needed."]
    return _envelope("sec_find_company", "SEC EDGAR company tickers file", url, {"query": query, "matches": matches}, notes)


def _duration_days(entry):
    try:
        start = datetime.strptime(entry["start"], "%Y-%m-%d")
        end = datetime.strptime(entry["end"], "%Y-%m-%d")
        return (end - start).days
    except (KeyError, ValueError, TypeError):
        return None


def sec_company_concept(args):
    cik, name = _resolve_cik(args.get("company"))
    concept = str(args.get("concept", "")).strip()
    if not _CONCEPT_RE.match(concept):
        raise ToolError("Provide an XBRL concept such as 'Revenues', 'RevenueFromContractWithCustomerExcludingAssessedTax', 'OperatingIncomeLoss' or 'Assets'.")
    taxonomy = str(args.get("taxonomy") or "us-gaap").strip()
    if not _TAXONOMY_RE.match(taxonomy):
        raise ToolError("Invalid taxonomy.")
    unit = str(args.get("unit") or "USD").strip()
    if not _UNIT_RE.match(unit):
        raise ToolError("Invalid unit.")
    period = str(args.get("period") or "annual").strip().lower()
    if period not in ("annual", "quarterly", "all"):
        raise ToolError("'period' must be 'annual', 'quarterly' or 'all'.")
    limit = _limit(args, 10, 100)

    url = "%s/api/xbrl/companyconcept/CIK%010d/%s/%s.json" % (SEC_DATA, cik, taxonomy, concept)
    payload = _sec_get(url)
    units = payload.get("units") or {}
    if unit not in units:
        raise ToolError("Concept '%s' has no '%s' values for this filer. Available units: %s." % (concept, unit, ", ".join(sorted(units)) or "none"))

    latest_by_period = {}
    for entry in units[unit]:
        days = _duration_days(entry)
        form = str(entry.get("form", ""))
        if period == "annual":
            if days is not None and not (340 <= days <= 390):
                continue
            if days is None and not form.startswith("10-K"):
                continue
        elif period == "quarterly":
            if days is None or not (80 <= days <= 100):
                continue
        key = (entry.get("start"), entry.get("end"))
        previous = latest_by_period.get(key)
        if previous is None or str(entry.get("filed", "")) > str(previous.get("filed", "")):
            latest_by_period[key] = entry
    rows = sorted(latest_by_period.values(), key=lambda e: str(e.get("end", "")), reverse=True)[:limit]
    values = [{
        "period_start": e.get("start"), "period_end": e.get("end"), "value": e.get("val"),
        "form": e.get("form"), "fiscal_year_of_filing": e.get("fy"), "fiscal_period": e.get("fp"),
        "filed": e.get("filed"), "accession": e.get("accn"), "frame": e.get("frame"),
    } for e in rows]
    notes = [
        "Each value is the most recently filed figure for its period (restatements supersede originals).",
        "fiscal_year_of_filing is the fiscal year of the filing that reported the value, which can differ from the period itself.",
    ]
    if not values:
        notes.append("No values matched the period filter. Try period='all' or another concept. Coverage incomplete / UNKNOWN.")
    data = {"cik": cik, "entity": payload.get("entityName") or name, "taxonomy": taxonomy, "concept": concept,
            "label": payload.get("label"), "unit": unit, "values": values}
    return _envelope("sec_company_concept", "SEC EDGAR XBRL companyconcept API", url, data, notes)


def sec_recent_filings(args):
    cik, name = _resolve_cik(args.get("company"))
    forms = [f.upper() for f in _as_list(args.get("form_types"), "form_types")]
    limit = _limit(args, 10, 100)
    url = "%s/submissions/CIK%010d.json" % (SEC_DATA, cik)
    payload = _sec_get(url)
    recent = ((payload.get("filings") or {}).get("recent")) or {}
    count = len(recent.get("accessionNumber") or [])
    filings = []
    for i in range(count):
        form = (recent.get("form") or [""] * count)[i]
        if forms and form.upper() not in forms:
            continue
        accession = recent["accessionNumber"][i]
        document = (recent.get("primaryDocument") or [""] * count)[i]
        filings.append({
            "form": form,
            "filing_date": (recent.get("filingDate") or [None] * count)[i],
            "report_date": (recent.get("reportDate") or [None] * count)[i],
            "accession": accession,
            "document_url": "%s/Archives/edgar/data/%d/%s/%s" % (SEC_WWW, cik, accession.replace("-", ""), document) if document else None,
            "description": (recent.get("primaryDocDescription") or [None] * count)[i],
        })
        if len(filings) >= limit:
            break
    data = {"cik": cik, "entity": payload.get("name") or name, "sic": payload.get("sic"),
            "sic_description": payload.get("sicDescription"), "fiscal_year_end": payload.get("fiscalYearEnd"),
            "filings": filings}
    notes = [] if filings else ["No filings matched in the recent-filings window. Older filings may exist."]
    return _envelope("sec_recent_filings", "SEC EDGAR submissions API", url, data, notes)


def sec_frame(args):
    concept = str(args.get("concept", "")).strip()
    if not _CONCEPT_RE.match(concept):
        raise ToolError("Provide an XBRL concept such as 'Revenues'.")
    period = str(args.get("period", "")).strip().upper()
    if not _FRAME_RE.match(period):
        raise ToolError("'period' must look like CY2024 (annual), CY2024Q1 (quarter) or CY2024Q4I (instant).")
    taxonomy = str(args.get("taxonomy") or "us-gaap").strip()
    unit = str(args.get("unit") or "USD").strip()
    if not _TAXONOMY_RE.match(taxonomy) or not _UNIT_RE.match(unit):
        raise ToolError("Invalid taxonomy or unit.")
    wanted = set()
    for value in _as_list(args.get("ciks"), "ciks"):
        if not value.isdigit():
            raise ToolError("'ciks' must contain numeric CIKs. Use sec_find_company to look them up.")
        wanted.add(int(value))
    top = _limit({"limit": args.get("top")}, 25, 200)

    url = "%s/api/xbrl/frames/%s/%s/%s/%s.json" % (SEC_DATA, taxonomy, concept, unit, period)
    payload = _sec_get(url)
    rows = payload.get("data") or []
    if wanted:
        rows = [r for r in rows if int(r.get("cik", -1)) in wanted]
    rows = sorted(rows, key=lambda r: (r.get("val") is None, -(r.get("val") or 0)))
    out = [{"cik": r.get("cik"), "entity": r.get("entityName"), "location": r.get("loc"),
            "period_start": r.get("start"), "period_end": r.get("end"), "value": r.get("val"),
            "accession": r.get("accn")} for r in rows[:top]]
    notes = ["A frame holds one value per filer that best fits the calendar period; fiscal years that do not match the calendar are aligned by the SEC's frame rules."]
    if wanted and len(out) < len(wanted):
        notes.append("%d requested CIK(s) did not report this concept for this frame (UNKNOWN, not zero)." % (len(wanted) - len(out)))
    data = {"taxonomy": taxonomy, "concept": concept, "unit": unit, "period": period,
            "label": payload.get("label"), "filers_in_frame": payload.get("pts"), "rows": out}
    return _envelope("sec_frame", "SEC EDGAR XBRL frames API", url, data, notes)


# --------------------------------------------------------------------------- tool registry

_COUNTRIES_SCHEMA = {
    "type": "array",
    "items": {"type": "string"},
    "description": "Country or group codes, for example [\"IND\", \"USA\"] (ISO3), or aggregates such as WLD.",
}

TOOLS = [
    {
        "name": "worldbank_indicator",
        "description": "World Bank World Development Indicators values by country and year (population, GDP, consumption, sector shares, internet use and about 1,500 more). Returns source, URL and retrieval time.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "indicator": {"type": "string", "description": "Indicator code, e.g. SP.POP.TOTL, NY.GDP.MKTP.CD, NY.GDP.PCAP.CD"},
                "countries": _COUNTRIES_SCHEMA,
                "start_year": {"type": "integer"},
                "end_year": {"type": "integer"},
                "most_recent_values": {"type": "integer", "description": "Return only the N most recent values per country (overrides years)."},
            },
            "required": ["indicator", "countries"],
        },
        "handler": worldbank_indicator,
    },
    {
        "name": "worldbank_search_indicators",
        "description": "Search the World Development Indicators catalog by keywords to find indicator codes.",
        "inputSchema": {
            "type": "object",
            "properties": {"query": {"type": "string"}, "limit": {"type": "integer"}},
            "required": ["query"],
        },
        "handler": worldbank_search_indicators,
    },
    {
        "name": "imf_weo_indicator",
        "description": "IMF DataMapper series (World Economic Outlook and related) by country and year, with projection years flagged and the IMF vintage named.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "indicator": {"type": "string", "description": "Indicator code, e.g. NGDP_RPCH (real GDP growth), PCPIPCH (inflation), NGDPD (GDP, USD bn)"},
                "countries": _COUNTRIES_SCHEMA,
                "start_year": {"type": "integer"},
                "end_year": {"type": "integer"},
            },
            "required": ["indicator", "countries"],
        },
        "handler": imf_weo_indicator,
    },
    {
        "name": "imf_list_indicators",
        "description": "Search the IMF DataMapper indicator catalog by keywords (empty query lists all).",
        "inputSchema": {
            "type": "object",
            "properties": {"query": {"type": "string"}, "limit": {"type": "integer"}},
        },
        "handler": imf_list_indicators,
    },
    {
        "name": "sec_find_company",
        "description": "Find SEC EDGAR filers by ticker or name; returns CIK numbers. Requires PM_SKILLS_SEC_CONTACT.",
        "inputSchema": {
            "type": "object",
            "properties": {"query": {"type": "string"}, "limit": {"type": "integer"}},
            "required": ["query"],
        },
        "handler": sec_find_company,
    },
    {
        "name": "sec_company_concept",
        "description": "One XBRL financial concept for one SEC filer over time (annual, quarterly or all), with form, period and filing date. Requires PM_SKILLS_SEC_CONTACT.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "company": {"type": "string", "description": "Ticker, CIK or unique name"},
                "concept": {"type": "string", "description": "e.g. Revenues, RevenueFromContractWithCustomerExcludingAssessedTax, OperatingIncomeLoss, GrossProfit, Assets"},
                "taxonomy": {"type": "string", "description": "Default us-gaap; dei or ifrs-full also exist"},
                "unit": {"type": "string", "description": "Default USD"},
                "period": {"type": "string", "enum": ["annual", "quarterly", "all"]},
                "limit": {"type": "integer"},
            },
            "required": ["company", "concept"],
        },
        "handler": sec_company_concept,
    },
    {
        "name": "sec_recent_filings",
        "description": "Recent SEC filings for a company (optionally filtered by form type such as 10-K, 10-Q, 8-K) with document links, SIC code and fiscal year end. Requires PM_SKILLS_SEC_CONTACT.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "company": {"type": "string"},
                "form_types": {"type": "array", "items": {"type": "string"}, "description": "For example [\"10-K\", \"10-Q\"]"},
                "limit": {"type": "integer"},
            },
            "required": ["company"],
        },
        "handler": sec_recent_filings,
    },
    {
        "name": "sec_frame",
        "description": "One XBRL concept across all SEC filers for one calendar period (e.g. Revenues for CY2024), optionally filtered to a list of CIKs; useful for peer benchmarks and supply-side market checks. Requires PM_SKILLS_SEC_CONTACT.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "concept": {"type": "string"},
                "period": {"type": "string", "description": "CY2024, CY2024Q1 or CY2024Q4I (instant)"},
                "taxonomy": {"type": "string"},
                "unit": {"type": "string"},
                "ciks": {"type": "array", "items": {"type": "string"}, "description": "Numeric CIKs as strings, for example [\"320193\"]"},
                "top": {"type": "integer", "description": "Rows to return, largest values first (default 25)"},
            },
            "required": ["concept", "period"],
        },
        "handler": sec_frame,
    },
]

_HANDLERS = {tool["name"]: tool["handler"] for tool in TOOLS}

INSTRUCTIONS = (
    "Free public data for strategy work: World Bank indicators, IMF World Economic Outlook series and SEC EDGAR "
    "filings and XBRL financials. Cite the returned source, series or concept code and retrieved_at in any claim. "
    "Errors mean coverage incomplete / UNKNOWN; never replace a failed call with remembered numbers."
)


def call_tool(name, arguments):
    """Run a tool; return (result_dict, is_error)."""
    handler = _HANDLERS.get(name)
    if handler is None:
        return {"error": "Unknown tool '%s'." % name}, True
    if arguments is None:
        arguments = {}
    if not isinstance(arguments, dict):
        return {"error": "Tool arguments must be a JSON object."}, True
    try:
        return handler(arguments), False
    except ToolError as exc:
        return {"error": str(exc), "tool": name, "retrieved_at": _now_iso()}, True
    except Exception as exc:  # defensive: never crash the server on one bad call
        _log("unexpected error in %s: %r" % (name, exc))
        return {"error": "Unexpected error in %s: %s. Coverage incomplete / UNKNOWN." % (name, exc), "tool": name}, True


def public_tool_list():
    return [{k: v for k, v in tool.items() if k != "handler"} for tool in TOOLS]


# --------------------------------------------------------------------------- JSON-RPC / MCP

def _response(msg_id, result=None, error=None):
    message = {"jsonrpc": "2.0", "id": msg_id}
    if error is not None:
        message["error"] = error
    else:
        message["result"] = result
    return message


def handle_message(message):
    """Handle one JSON-RPC message. Returns a response dict, or None for notifications."""
    if not isinstance(message, dict) or message.get("jsonrpc") != "2.0":
        return _response(message.get("id") if isinstance(message, dict) else None,
                         error={"code": -32600, "message": "Invalid Request"})
    method = message.get("method")
    msg_id = message.get("id")
    is_notification = "id" not in message
    params = message.get("params") or {}

    if method is None:
        return None  # a response from the client; this server sends no requests
    if is_notification:
        return None  # notifications/initialized, notifications/cancelled, etc.

    if method == "initialize":
        requested = str(params.get("protocolVersion") or "")
        version = requested if requested in SUPPORTED_PROTOCOL_VERSIONS else LATEST_PROTOCOL_VERSION
        return _response(msg_id, {
            "protocolVersion": version,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            "instructions": INSTRUCTIONS,
        })
    if method == "ping":
        return _response(msg_id, {})
    if method == "tools/list":
        return _response(msg_id, {"tools": public_tool_list()})
    if method == "tools/call":
        name = params.get("name")
        if name not in _HANDLERS:
            return _response(msg_id, error={"code": -32602, "message": "Unknown tool: %s" % name})
        result, is_error = call_tool(name, params.get("arguments"))
        return _response(msg_id, {
            "content": [{"type": "text", "text": json.dumps(result, ensure_ascii=False, indent=2)}],
            "isError": is_error,
        })
    if method in ("resources/list", "prompts/list"):
        key = "resources" if method.startswith("resources") else "prompts"
        return _response(msg_id, {key: []})
    return _response(msg_id, error={"code": -32601, "message": "Method not found: %s" % method})


def serve(stdin=None, stdout=None):
    stdin = stdin or sys.stdin
    stdout = stdout or sys.stdout
    _log("server %s %s started" % (SERVER_NAME, SERVER_VERSION))
    for line in stdin:
        line = line.strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            reply = _response(None, error={"code": -32700, "message": "Parse error"})
            stdout.write(json.dumps(reply) + "\n")
            stdout.flush()
            continue
        if isinstance(message, list):
            replies = [r for r in (handle_message(m) for m in message) if r is not None]
            if replies:
                stdout.write(json.dumps(replies) + "\n")
                stdout.flush()
            continue
        reply = handle_message(message)
        if reply is not None:
            stdout.write(json.dumps(reply) + "\n")
            stdout.flush()


def main(argv):
    if len(argv) >= 2 and argv[1] == "list":
        for tool in TOOLS:
            print("%-28s %s" % (tool["name"], tool["description"]))
        return 0
    if len(argv) >= 3 and argv[1] == "call":
        try:
            arguments = json.loads(argv[3]) if len(argv) >= 4 else {}
        except json.JSONDecodeError:
            print(json.dumps({"error": "Arguments must be a JSON object string."}))
            return 2
        result, is_error = call_tool(argv[2], arguments)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 1 if is_error else 0
    if len(argv) >= 2 and argv[1] in ("-h", "--help", "help"):
        print(__doc__)
        return 0
    serve()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
