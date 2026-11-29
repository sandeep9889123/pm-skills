"""Offline tests for the consulting-public-data MCP server.

No network access: HTTP is replaced by canned payloads. These tests prove the
protocol handling, input validation, fail-closed error behaviour and response
shaping. They do not prove the public APIs are currently available.
"""

import ast
import importlib.util
import io
import json
import os
import sys
import unittest
import urllib.error
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SERVER_PATH = ROOT / "pm-strategy-consulting" / "connectors" / "public_data_mcp.py"

EXPECTED_TOOLS = {
    "worldbank_indicator", "worldbank_search_indicators", "imf_weo_indicator", "imf_list_indicators",
    "sec_find_company", "sec_company_concept", "sec_recent_filings", "sec_frame",
}


def load_server():
    spec = importlib.util.spec_from_file_location("public_data_mcp_under_test", SERVER_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.SEC_MIN_INTERVAL_SECONDS = 0
    return module


class FakeHttp:
    """Route URLs to canned JSON payloads; record calls."""

    def __init__(self, routes):
        self.routes = routes
        self.calls = []

    def __call__(self, url, headers=None):
        self.calls.append((url, headers))
        for fragment, payload in self.routes.items():
            if fragment in url:
                if isinstance(payload, Exception):
                    raise payload
                return payload
        raise AssertionError("unexpected URL in test: %s" % url)


def no_http(url, headers=None):
    raise AssertionError("HTTP must not be called for invalid input: %s" % url)


class ServerTestCase(unittest.TestCase):
    def setUp(self):
        self.server = load_server()

    def call(self, name, args):
        return self.server.call_tool(name, args)


class TestProtocol(ServerTestCase):
    def test_initialize_negotiates_supported_version(self):
        reply = self.server.handle_message({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                                           "params": {"protocolVersion": "2025-06-18"}})
        self.assertEqual(reply["result"]["protocolVersion"], "2025-06-18")
        self.assertEqual(reply["result"]["capabilities"], {"tools": {"listChanged": False}})
        self.assertEqual(reply["result"]["serverInfo"]["name"], "consulting-public-data")

    def test_initialize_unknown_version_falls_back_to_latest(self):
        reply = self.server.handle_message({"jsonrpc": "2.0", "id": 2, "method": "initialize",
                                           "params": {"protocolVersion": "1999-01-01"}})
        self.assertEqual(reply["result"]["protocolVersion"], self.server.LATEST_PROTOCOL_VERSION)

    def test_tools_list_shape(self):
        reply = self.server.handle_message({"jsonrpc": "2.0", "id": 3, "method": "tools/list"})
        tools = reply["result"]["tools"]
        self.assertEqual({t["name"] for t in tools}, EXPECTED_TOOLS)
        for tool in tools:
            self.assertNotIn("handler", tool)
            self.assertEqual(tool["inputSchema"]["type"], "object")
            self.assertTrue(tool["description"])
            json.dumps(tool)  # serialisable

    def test_ping_notifications_unknown_methods(self):
        self.assertEqual(self.server.handle_message({"jsonrpc": "2.0", "id": 4, "method": "ping"})["result"], {})
        self.assertIsNone(self.server.handle_message({"jsonrpc": "2.0", "method": "notifications/initialized"}))
        reply = self.server.handle_message({"jsonrpc": "2.0", "id": 5, "method": "nope"})
        self.assertEqual(reply["error"]["code"], -32601)
        reply = self.server.handle_message({"id": 6, "method": "ping"})
        self.assertEqual(reply["error"]["code"], -32600)

    def test_unknown_tool_is_protocol_error(self):
        reply = self.server.handle_message({"jsonrpc": "2.0", "id": 7, "method": "tools/call",
                                           "params": {"name": "nope", "arguments": {}}})
        self.assertEqual(reply["error"]["code"], -32602)

    def test_tool_errors_are_reported_in_content(self):
        self.server._http_get_json = no_http
        reply = self.server.handle_message({"jsonrpc": "2.0", "id": 8, "method": "tools/call",
                                           "params": {"name": "worldbank_indicator", "arguments": {"indicator": "bad code!", "countries": ["IND"]}}})
        self.assertTrue(reply["result"]["isError"])
        self.assertEqual(reply["result"]["content"][0]["type"], "text")

    def test_serve_loop_handles_parse_errors_and_batches(self):
        stdin = io.StringIO("\n".join([
            "not json",
            json.dumps({"jsonrpc": "2.0", "id": 1, "method": "ping"}),
            json.dumps([{"jsonrpc": "2.0", "id": 2, "method": "ping"}, {"jsonrpc": "2.0", "method": "notifications/initialized"}]),
            "",
        ]))
        stdout = io.StringIO()
        with mock.patch.object(sys, "stderr", io.StringIO()):
            self.server.serve(stdin, stdout)
        lines = [json.loads(line) for line in stdout.getvalue().splitlines()]
        self.assertEqual(lines[0]["error"]["code"], -32700)
        self.assertEqual(lines[1], {"jsonrpc": "2.0", "id": 1, "result": {}})
        self.assertEqual(lines[2], [{"jsonrpc": "2.0", "id": 2, "result": {}}])


class TestWorldBank(ServerTestCase):
    PAYLOAD = [
        {"page": 1, "pages": 1, "per_page": 20000, "total": 3, "lastupdated": "2026-11-11"},
        [
            {"indicator": {"id": "SP.POP.TOTL", "value": "Population, total"}, "country": {"id": "IN", "value": "India"},
             "countryiso3code": "IND", "date": "2024", "value": 100},
            {"indicator": {"id": "SP.POP.TOTL", "value": "Population, total"}, "country": {"id": "IN", "value": "India"},
             "countryiso3code": "IND", "date": "2023", "value": None},
            {"indicator": {"id": "SP.POP.TOTL", "value": "Population, total"}, "country": {"id": "BR", "value": "Brazil"},
             "countryiso3code": "BRA", "date": "2024", "value": 50},
        ],
    ]

    def test_indicator_success_and_null_handling(self):
        fake = FakeHttp({"/indicator/SP.POP.TOTL": self.PAYLOAD})
        self.server._http_get_json = fake
        result, is_error = self.call("worldbank_indicator", {"indicator": "SP.POP.TOTL", "countries": ["IND", "BRA"], "start_year": 2023, "end_year": 2024})
        self.assertFalse(is_error)
        self.assertIn("IND;BRA", fake.calls[0][0])
        self.assertIn("date=2023%3A2024", fake.calls[0][0])
        self.assertEqual(result["data"]["indicator_name"], "Population, total")
        self.assertEqual(len(result["data"]["observations"]), 3)
        self.assertTrue(any("UNKNOWN, not zero" in n for n in result["notes"]))
        for key in ("source", "url", "retrieved_at", "evidence_note"):
            self.assertTrue(result[key])

    def test_api_error_message_fails_closed(self):
        self.server._http_get_json = FakeHttp({"/indicator/": [{"message": [{"id": "120", "key": "Invalid value", "value": "bad"}]}]})
        result, is_error = self.call("worldbank_indicator", {"indicator": "XX.FAKE", "countries": "IND"})
        self.assertTrue(is_error)
        self.assertIn("Coverage incomplete / UNKNOWN", result["error"])

    def test_input_validation_blocks_requests(self):
        self.server._http_get_json = no_http
        for args in (
            {"indicator": "SP.POP.TOTL"},
            {"indicator": "SP.POP.TOTL", "countries": ["IND/../x"]},
            {"indicator": "SP POP", "countries": ["IND"]},
            {"indicator": "SP.POP.TOTL", "countries": ["IND"], "start_year": 2025, "end_year": 2020},
        ):
            result, is_error = self.call("worldbank_indicator", args)
            self.assertTrue(is_error, args)

    def test_search_filters_catalog(self):
        catalog = [{"page": 1}, [
            {"id": "IT.NET.USER.ZS", "name": "Individuals using the Internet (% of population)", "unit": ""},
            {"id": "SP.POP.TOTL", "name": "Population, total", "unit": ""},
        ]]
        self.server._http_get_json = FakeHttp({"/sources/2/indicators": catalog})
        result, is_error = self.call("worldbank_search_indicators", {"query": "internet population"})
        self.assertFalse(is_error)
        self.assertEqual([m["id"] for m in result["data"]["matches"]], ["IT.NET.USER.ZS"])


class TestImf(ServerTestCase):
    def test_series_filtering_and_projection_flags(self):
        this_year = datetime.now(timezone.utc).year
        values = {"NGDP_RPCH": {"IND": {str(this_year - 1): 7.0, str(this_year): 6.5, str(this_year + 1): 6.4}, "USA": {str(this_year): 2.0}}}
        catalog = {"indicators": {"NGDP_RPCH": {"label": "Real GDP growth", "unit": "Annual percent change", "source": "World Economic Outlook (test vintage)"}}}
        self.server._http_get_json = FakeHttp({"/api/v1/indicators": catalog, "/api/v1/NGDP_RPCH": {"values": values}})
        result, is_error = self.call("imf_weo_indicator", {"indicator": "NGDP_RPCH", "countries": ["IND", "FRA"], "start_year": this_year - 1})
        self.assertFalse(is_error)
        series = result["data"]["series"]
        self.assertEqual({r["country"] for r in series}, {"IND"})
        self.assertEqual([r["projection"] for r in series], [False, True, True])
        self.assertEqual(result["data"]["vintage"], "World Economic Outlook (test vintage)")
        self.assertTrue(any("FRA" in n and "UNKNOWN" in n for n in result["notes"]))

    def test_unknown_indicator_fails_closed(self):
        self.server._http_get_json = FakeHttp({"/api/v1/NOTREAL": {"countries": {}}})
        result, is_error = self.call("imf_weo_indicator", {"indicator": "NOTREAL", "countries": ["IND"]})
        self.assertTrue(is_error)
        self.assertIn("UNKNOWN", result["error"])


class TestSec(ServerTestCase):
    TICKERS = {"0": {"cik_str": 320193, "ticker": "AAPL", "title": "Apple Inc."},
               "1": {"cik_str": 789019, "ticker": "MSFT", "title": "MICROSOFT CORP"},
               "2": {"cik_str": 70858, "ticker": "BAC", "title": "BANK OF AMERICA CORP"},
               "3": {"cik_str": 1000275, "ticker": "RY", "title": "ROYAL BANK OF CANADA"}}

    def setUp(self):
        super().setUp()
        self.env = mock.patch.dict(os.environ, {"PM_SKILLS_SEC_CONTACT": "Test User test@example.com"}, clear=False)
        self.env.start()

    def tearDown(self):
        self.env.stop()

    def test_contact_required(self):
        self.server._http_get_json = no_http
        with mock.patch.dict(os.environ, {"PM_SKILLS_SEC_CONTACT": "", "SEC_USER_AGENT": ""}):
            result, is_error = self.call("sec_find_company", {"query": "AAPL"})
        self.assertTrue(is_error)
        self.assertIn("fair-access", result["error"])

    def test_user_agent_carries_contact(self):
        fake = FakeHttp({"company_tickers.json": self.TICKERS})
        self.server._http_get_json = fake
        result, is_error = self.call("sec_find_company", {"query": "msft"})
        self.assertFalse(is_error)
        self.assertEqual(result["data"]["matches"][0]["cik"], 789019)
        self.assertIn("test@example.com", fake.calls[0][1]["User-Agent"])

    def test_ambiguous_name_is_an_error_with_candidates(self):
        self.server._http_get_json = FakeHttp({"company_tickers.json": self.TICKERS})
        result, is_error = self.call("sec_company_concept", {"company": "bank", "concept": "Revenues"})
        self.assertTrue(is_error)
        self.assertIn("BAC", result["error"])

    def test_company_concept_annual_dedup_latest_filing(self):
        concept = {"entityName": "Apple Inc.", "label": "Revenue", "units": {"USD": [
            {"start": "2023-10-01", "end": "2024-09-28", "val": 390, "form": "10-K", "fy": 2024, "fp": "FY", "filed": "2024-11-01", "accn": "a"},
            {"start": "2023-10-01", "end": "2024-09-28", "val": 391, "form": "10-K", "fy": 2025, "fp": "FY", "filed": "2025-10-31", "accn": "b"},
            {"start": "2024-06-30", "end": "2024-09-28", "val": 95, "form": "10-K", "fy": 2024, "fp": "FY", "filed": "2024-11-01", "accn": "a"},
            {"start": "2024-09-29", "end": "2025-09-27", "val": 416, "form": "10-K", "fy": 2025, "fp": "FY", "filed": "2025-10-31", "accn": "b"},
        ]}}
        fake = FakeHttp({"company_tickers.json": self.TICKERS, "/companyconcept/CIK0000320193/us-gaap/Revenues.json": concept})
        self.server._http_get_json = fake
        result, is_error = self.call("sec_company_concept", {"company": "AAPL", "concept": "Revenues"})
        self.assertFalse(is_error)
        values = result["data"]["values"]
        self.assertEqual([v["value"] for v in values], [416, 391])  # quarter excluded, restatement wins

    def test_missing_unit_lists_available(self):
        concept = {"entityName": "X", "units": {"shares": []}}
        self.server._http_get_json = FakeHttp({"/companyconcept/": concept})
        result, is_error = self.call("sec_company_concept", {"company": "320193", "concept": "Revenues"})
        self.assertTrue(is_error)
        self.assertIn("shares", result["error"])

    def test_recent_filings_document_urls(self):
        submissions = {"name": "Apple Inc.", "sic": "3571", "sicDescription": "Electronic Computers", "fiscalYearEnd": "0927",
                       "filings": {"recent": {"accessionNumber": ["0000320193-26-000026", "0000320193-26-000020"],
                                              "form": ["10-K", "10-Q"], "filingDate": ["2026-11-03", "2026-07-31"],
                                              "reportDate": ["2026-09-26", "2026-06-27"], "primaryDocument": ["aapl-10k.htm", "aapl-10q.htm"],
                                              "primaryDocDescription": ["10-K", "10-Q"]}}}
        self.server._http_get_json = FakeHttp({"/submissions/CIK0000320193.json": submissions})
        result, is_error = self.call("sec_recent_filings", {"company": "320193", "form_types": ["10-K"]})
        self.assertFalse(is_error)
        filings = result["data"]["filings"]
        self.assertEqual(len(filings), 1)
        self.assertEqual(filings[0]["document_url"], "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-10k.htm")

    def test_frame_filters_and_flags_missing_ciks(self):
        frame = {"label": "Revenues", "pts": 3, "data": [
            {"cik": 1, "entityName": "A", "val": 10}, {"cik": 2, "entityName": "B", "val": 30}, {"cik": 3, "entityName": "C", "val": 20}]}
        self.server._http_get_json = FakeHttp({"/frames/us-gaap/Revenues/USD/CY2024.json": frame})
        result, is_error = self.call("sec_frame", {"concept": "Revenues", "period": "cy2024", "ciks": ["2", "3", "99"]})
        self.assertFalse(is_error)
        self.assertEqual([r["value"] for r in result["data"]["rows"]], [30, 20])
        self.assertTrue(any("UNKNOWN, not zero" in n for n in result["notes"]))

    def test_frame_period_validation(self):
        self.server._http_get_json = no_http
        result, is_error = self.call("sec_frame", {"concept": "Revenues", "period": "2024"})
        self.assertTrue(is_error)


class TestHttpFailure(ServerTestCase):
    def test_network_errors_become_unknown(self):
        with mock.patch("urllib.request.urlopen", side_effect=urllib.error.URLError("offline")):
            result, is_error = self.call("worldbank_indicator", {"indicator": "SP.POP.TOTL", "countries": ["IND"]})
        self.assertTrue(is_error)
        self.assertIn("Coverage incomplete / UNKNOWN", result["error"])

    def test_http_404_becomes_unknown(self):
        error = urllib.error.HTTPError("https://example.test", 404, "Not Found", hdrs=None, fp=None)
        with mock.patch("urllib.request.urlopen", side_effect=error):
            result, is_error = self.call("imf_list_indicators", {"query": "gdp"})
        self.assertTrue(is_error)
        self.assertIn("404", result["error"])


class TestPackagingHygiene(unittest.TestCase):
    def test_standard_library_only(self):
        tree = ast.parse(SERVER_PATH.read_text(encoding="utf-8"))
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        allowed = {"json", "os", "re", "sys", "time", "urllib", "datetime"}
        self.assertEqual(imported - allowed, set(), "connector must stay dependency-free")

    def test_cli_list(self):
        server = load_server()
        out = io.StringIO()
        with mock.patch.object(sys, "stdout", out):
            code = server.main(["public_data_mcp.py", "list"])
        self.assertEqual(code, 0)
        for name in EXPECTED_TOOLS:
            self.assertIn(name, out.getvalue())

    def test_version_matches_plugin_manifest(self):
        server = load_server()
        manifest = json.loads((ROOT / "pm-strategy-consulting" / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(server.SERVER_VERSION, manifest["version"])


if __name__ == "__main__":
    unittest.main()
