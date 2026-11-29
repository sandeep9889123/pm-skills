# Connectors for pm-strategy-consulting

The skills in this plugin work without any connector. Connectors make the evidence better: they pull current figures from authoritative free sources and return the source, request URL and retrieval time so claims can be cited and checked.

Two kinds of connector ship with the plugin:

1. **`consulting-public-data`**, a small MCP server in this folder (`public_data_mcp.py`). Free public data, no API keys, Python standard library only.
2. **Skill-to-skill hand-offs**, the Reliability Handoff protocol in `../references/skill-chain-and-handoffs.md`, which connects the 36 skills without losing evidence states.

If neither MCP nor browsing is available, the skills mark external claims `coverage incomplete / UNKNOWN` instead of inventing numbers.

## consulting-public-data tools

| Tool | Source | Key needed | Use for |
|---|---|---|---|
| `worldbank_indicator` | World Bank World Development Indicators | No | Population, GDP, GDP per capita, consumption, sector shares, digital and infrastructure indicators by country and year |
| `worldbank_search_indicators` | World Bank WDI catalog | No | Finding indicator codes by keyword |
| `imf_weo_indicator` | IMF DataMapper (World Economic Outlook and related) | No | Growth, inflation, fiscal series; projection years flagged; IMF vintage named |
| `imf_list_indicators` | IMF DataMapper catalog | No | Finding IMF indicator codes |
| `sec_find_company` | SEC EDGAR company tickers | Contact email | Ticker or name to CIK |
| `sec_company_concept` | SEC EDGAR XBRL companyconcept | Contact email | One financial line item for one US filer over time |
| `sec_recent_filings` | SEC EDGAR submissions | Contact email | Recent 10-K, 10-Q, 8-K filings with document links, SIC code |
| `sec_frame` | SEC EDGAR XBRL frames | Contact email | One line item across all US filers for a period (peer screens, supply-side sizing) |

SEC's fair-access policy requires a User-Agent that names you and gives a contact email. The server never invents one. Set it as shown below, or the SEC tools return an explanatory error while the World Bank and IMF tools keep working.

## Install

### Claude Code / Cowork (automatic)

When the `pm-strategy-consulting` plugin is enabled, Claude Code starts the server from the plugin's `.mcp.json`:

```json
{
  "mcpServers": {
    "consulting-public-data": {
      "command": "python3",
      "args": ["${CLAUDE_PLUGIN_ROOT}/connectors/public_data_mcp.py"],
      "env": { "PM_SKILLS_SEC_CONTACT": "${user_config.sec_contact}" }
    }
  }
}
```

The plugin asks for the optional `sec_contact` value when it is enabled. Requirements: Python 3.9 or later available as `python3`. On Windows, if only `python` exists, edit the command in a project-level `.mcp.json` copy.

### Claude Code without the plugin

```bash
claude mcp add --transport stdio consulting-public-data --env PM_SKILLS_SEC_CONTACT="Your Name you@example.com" -- python3 /absolute/path/to/pm-skills/pm-strategy-consulting/connectors/public_data_mcp.py
```

### Codex

Add to `~/.codex/config.toml`:

```toml
[mcp_servers.consulting-public-data]
command = "python3"
args = ["/absolute/path/to/pm-skills/pm-strategy-consulting/connectors/public_data_mcp.py"]
env = { PM_SKILLS_SEC_CONTACT = "Your Name you@example.com" }
```

### Claude Desktop, Cursor and other MCP clients

Use the client's stdio MCP configuration with command `python3` and the absolute path to `public_data_mcp.py`, plus the `PM_SKILLS_SEC_CONTACT` environment variable.

### ChatGPT and other chat products

These usually connect only to remote (HTTP) MCP servers. This server is local (stdio). Two alternatives:

1. Let the model browse the public APIs directly using `data-source-playbook.md` in this folder (works whenever web browsing is available).
2. Run the server on a machine you control and expose it through an MCP-compatible HTTP bridge. This is outside the scope of this plugin; check your product's connector documentation.

### Command line (no MCP at all)

```bash
python3 public_data_mcp.py list
python3 public_data_mcp.py call worldbank_indicator '{"indicator":"SP.POP.TOTL","countries":["IND","BRA"],"most_recent_values":3}'
PM_SKILLS_SEC_CONTACT="Your Name you@example.com" python3 public_data_mcp.py call sec_company_concept '{"company":"MSFT","concept":"Revenues","limit":5}'
```

## Reliability behaviour

- Every result carries `source`, `url`, `retrieved_at`, an evidence note and any caveats (nulls are `UNKNOWN`, IMF projection years are flagged, SEC values are the latest filed figure for each period).
- Errors return `isError: true` with a message ending in "Coverage incomplete / UNKNOWN".
- No caching across runs and no data stored on disk. A small in-memory cache holds catalogs during one session.
- No telemetry, no third-party packages, no API keys.

## Verification status

The server was exercised against the live World Bank, IMF and SEC endpoints and through the official MCP Python SDK client during development (see `CHANGELOG.md`, v2.4.0). The repository's automated tests run offline with mocked responses, so CI does not depend on these services being available. Public APIs change; if a tool starts failing, the error message names the URL so the change can be diagnosed.

## Other free connectors that pair well

- The reference **Fetch** MCP server from the Model Context Protocol project reads arbitrary web pages as text; useful for filings text, regulator pages and annual reports.
- Your own document stores (Google Drive, SharePoint, Notion) via their official connectors, for client data under the fact-base rules.

Install third-party servers only from sources you trust, and review their permissions.
