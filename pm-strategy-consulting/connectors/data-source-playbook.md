# Free Data Source Playbook (no MCP required)

For any LLM that can browse the web but cannot run the `consulting-public-data` MCP server, for example when the repository link is shared with a chat assistant. Each source below is free. Cite the URL, series code and access date for every number used, and mark anything you cannot retrieve as `coverage incomplete / UNKNOWN`.

## Macro and country data

| Need | Source | Direct API pattern (JSON) |
|---|---|---|
| Population, GDP, GDP per capita, sector shares, consumption, internet use | World Bank World Development Indicators | `https://api.worldbank.org/v2/country/IND;USA/indicator/SP.POP.TOTL?format=json&date=2020:2025` |
| Find a World Bank indicator code | World Bank catalog | `https://api.worldbank.org/v2/sources/2/indicators?format=json&per_page=2000` |
| Real GDP growth, inflation, fiscal balance (with projections) | IMF DataMapper (World Economic Outlook) | `https://www.imf.org/external/datamapper/api/v1/NGDP_RPCH` (returns all countries; filter locally) |
| IMF indicator list and vintage | IMF DataMapper | `https://www.imf.org/external/datamapper/api/v1/indicators` |

Commonly used World Bank codes: `SP.POP.TOTL` population; `NY.GDP.MKTP.CD` GDP (current US$); `NY.GDP.PCAP.CD` GDP per capita (current US$); `NY.GDP.MKTP.KD.ZG` GDP growth; `FP.CPI.TOTL.ZG` consumer price inflation; `SP.URB.TOTL.IN.ZS` urban population share; `IT.NET.USER.ZS` internet users share. Confirm each code's definition on the World Bank site before relying on it.

Commonly used IMF codes: `NGDP_RPCH` real GDP growth; `NGDPD` GDP in current US$ billions; `NGDPDPC` GDP per capita; `PCPIPCH` inflation. Years from the current year onward are IMF projections; attribute them to the IMF and name the vintage.

## Company financials

| Need | Source | Pattern |
|---|---|---|
| US-listed company filings (10-K, 10-Q, 8-K) | SEC EDGAR | `https://data.sec.gov/submissions/CIK0000320193.json` (10-digit CIK) |
| One XBRL line item over time | SEC EDGAR XBRL | `https://data.sec.gov/api/xbrl/companyconcept/CIK0000320193/us-gaap/Revenues.json` |
| One line item across all filers for a period | SEC EDGAR XBRL frames | `https://data.sec.gov/api/xbrl/frames/us-gaap/Revenues/USD/CY2024.json` |
| Ticker to CIK | SEC | `https://www.sec.gov/files/company_tickers.json` |

SEC requires automated clients to send a User-Agent with a name and email. A browsing assistant may not be able to set it; if requests are refused, use the human-readable EDGAR pages instead and say so.

For companies listed outside the US, use the company's own annual report and the stock exchange or company-registry filings for that country. Many registries require login or payment; when a source is not reachable, mark the claim `UNKNOWN` rather than substituting a secondary estimate silently.

## Sector and market sources (check terms of use)

- National statistical offices and central banks for country sector data.
- Regulators' published statistics (telecoms, energy, banking, insurance, health).
- Industry associations' published reports (often summaries are free; check dates and definitions).
- Company investor presentations for segment data and stated strategies.

Analyst reports and paid databases are secondary sources. Record the publisher, date, market definition and method before using any figure, and mark old figures `STALE`.

## Evidence rules when browsing

1. Prefer the primary source over articles quoting it.
2. Record the exact URL, the series or table name and the access date.
3. Check the definition (nominal vs real, currency, year basis, geography).
4. If two sources disagree, show both and explain the difference; do not average.
5. A search that finds nothing is not proof of absence.
