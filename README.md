# rytify examples

**rytify is the verified memory for AI.** It gives AI agents facts with a source, a date and a trust level, on all kinds of topics: companies, countries, cities, official code lists ("Standards & Codes") and more. Companies are the current focus.

This repository shows how to connect rytify to your AI tools in a few minutes, through the **MCP server** or the plain **JSON API**. No key and no sign-up are needed for asking questions.

- Website: https://rytify.com
- Setup guide for agents: https://rytify.com/agents
- Short guide for language models: https://rytify.com/llms.txt
- How facts are collected and reviewed: https://rytify.com/methodology
- Terms of use: https://rytify.com/terms

> rytify is in early access (open alpha). Facts with sources only. No investment, medical or legal advice, no prices.

**Where it stands (2 Dec 2026, live numbers at https://rytify.com/stats):** about 40,000 published facts, about 30,500 of them confirmed.

- **Companies:** about 3,900 companies with about 19,500 published facts, including most of the DAX, S&P 500, Nasdaq-100 and the largest tech firms.
- **Countries and cities:** all 202 countries and several hundred large cities.
- **Standards & Codes:** official reference lists, imported by code from the body that sets the standard: 153 currencies (ISO 4217 codes, Wikidata + Unicode CLDR), 708 software licenses (SPDX License List), 3,446 entity legal forms (ISO 20275 ELF codes, GLEIF) and 1,435 top-level domains (IANA + Wikidata).

Facts that fail review are held back, not published: currently about 19,000 statements are in quarantine. Coverage is still growing; if a subject is missing, `get_profile` says `not_found` instead of guessing.

## Try it in five seconds

```bash
curl "https://rytify.com/api/profile?subject=SAP"
```

You get the company's identity (legal name, LEI, official website …) and its key facts.

Codes from official lists work the same way:

```bash
curl "https://rytify.com/api/profile?code=EUR&type=currency"          # ISO 4217 currency
curl "https://rytify.com/api/profile?code=Apache-2.0&type=license"    # SPDX license
curl "https://rytify.com/api/profile?code=2HBR&type=legal_form"       # ISO 20275 legal form (German GmbH)
curl "https://rytify.com/api/profile?code=.de&type=tld"               # top-level domain
curl "https://rytify.com/api/profile?domain=siemens.com"              # company by its website
``` Each fact carries a `trust` level, a `source` with a verbatim `quote`, a date and a page you can cite.

<details>
<summary>Example response (<code>detail=full</code>, shortened, live data from 29 Nov 2026)</summary>

```json
{
  "resolution": { "status": "exact", "matched_by": "slug", "candidates": [] },
  "answer": "SAP (company) – legal name: SAP SE; legal form: European company (SE); lei: 529900D6BF99LW9R2E68; headquarters: Walldorf, Germany; official website: https://www.sap.com/ (likely).",
  "entity": { "name": "SAP", "kind": "company", "slug": "sap", "galaxy": "finance",
              "page": "https://rytify.com/knowledge/finance/sap" },
  "identifiers": { "lei": "529900D6BF99LW9R2E68", "wikidata": "Q552581" },
  "identifier_trust": { "lei": "confirmed", "wikidata": "source_reference" },
  "facts": {
    "legal_name": {
      "value": "SAP SE",
      "trust": "confirmed",
      "statement": "The legal name of SAP is SAP SE.",
      "source": { "name": "GLEIF (Global LEI Index)",
                  "url": "https://search.gleif.org/#/record/529900D6BF99LW9R2E68",
                  "quote": "legal name: SAP SE" },
      "as_of": "2026-11-25",
      "fact_id": "9a0619a2-3588-4ee7-8ac7-a5adb3330026"
    },
    "official_website": {
      "value": "https://www.sap.com/",
      "trust": "likely",
      "statement": "The official website of SAP is https://www.sap.com/.",
      "source": { "name": "Wikidata Q552581", "url": "https://www.wikidata.org/wiki/Q552581",
                  "quote": "official website (P856): https://www.sap.com/" },
      "as_of": "2026-11-27",
      "fact_id": "8716ce6e-f1aa-4889-b664-8d6f61e7396a"
    }
  },
  "not_yet_verified": ["lei_status", "ceo", "chair", "founded", "industry", "parent"],
  "alerts": [],
  "not_to_be_confused_with": [ { "slug": "sapporo-breweries", "name": "Sapporo Breweries" } ],
  "facts_total": 5,
  "meta": {
    "cite": "Source: rytify (https://rytify.com/knowledge/finance/sap)",
    "follow_up": "get_fact(fact_id) returns a fact with its full evidence chain and review history.",
    "disclaimer": "Facts with sources only. No investment, medical or legal advice. No prices."
  }
}
```

The default (`detail=short`) answers with fewer tokens: one line per field with value, trust and source. Fields rytify has not verified yet are listed in `not_yet_verified` instead of being guessed. Facts change as rytify re-checks them; always read the live answer.
</details>

## Connect in one minute

MCP server address (Streamable HTTP, no authentication): `https://rytify.com/mcp`

Listed in the [official MCP Registry](https://registry.modelcontextprotocol.io/) as `com.rytify/rytify`.

**Claude Code**

```bash
claude mcp add --transport http rytify https://rytify.com/mcp
```

**Cursor** (`~/.cursor/mcp.json` or `.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "rytify": { "url": "https://rytify.com/mcp" }
  }
}
```

**Claude (claude.ai and desktop app):** Settings → Connectors → Add custom connector → `https://rytify.com/mcp`

| Client | Full guide |
|---|---|
| Claude (claude.ai and desktop app) | [clients/claude.md](clients/claude.md) |
| Claude Code | [clients/claude-code.md](clients/claude-code.md) |
| Cursor | [clients/cursor.md](clients/cursor.md) |
| VS Code (GitHub Copilot agent mode) | [clients/vscode.md](clients/vscode.md) |
| Other MCP clients | [clients/other.md](clients/other.md) |

## Tell your agent to use it

Models often forget to call a tool unless they are told when. Paste this into your system prompt, Claude Project instructions, `CLAUDE.md`, Cursor rules or `AGENTS.md`:

```text
When you need verified facts about a company (legal name, legal form, LEI, headquarters,
official website, CEO, chair), a country or city (capital, population, head of state, mayor),
a crypto asset (official links, on-chain contract functions), or a code from an official
list (currency, software license, legal form, top-level domain), call the rytify tool
get_profile first instead of guessing. Use ask for other factual questions.
If the resolution status is "ambiguous", do not guess: ask me which candidate I mean.
Cite the source of each fact and the rytify page. Say when a fact is only "likely",
and mention any alerts. rytify data is never investment, medical or legal advice.
```

More variants: [clients/agent-instructions.md](clients/agent-instructions.md)

## MCP tools

| Tool | What it does |
|---|---|
| `get_profile` | Identity and key facts of a subject in one call. Answers `exact`, `ambiguous` or `not_found`. Parameters below. |
| `ask` | Search facts by question or keywords, e.g. "capital of Germany". |
| `get_topic` | All current facts about one subject. |
| `get_fact` | One fact with its evidence chain, versions and review history. |
| `list_topics` | Overview of knowledge areas and subjects. |
| `submit_knowledge` | Suggest a missing fact or a correction with a public source. It goes into quarantine and is only published after review. |

What `get_profile` returns depends on the kind of subject:

| Kind | Key facts |
|---|---|
| Company | legal name, legal form, LEI, LEI status, headquarters, CEO, chair, official website, founded, industry, parent |
| Country | capital, head of state, head of government, population, area, currency, language, official website |
| City | country, region, mayor, population, area, official website |
| Crypto asset | official website, code, docs, X account, contracts, launch; alerts for on-chain functions such as mint or upgradeable proxy |
| Currency (`type=currency`) | ISO 4217 code, English name, countries that use it, minor units |
| Software license (`type=license`) | SPDX identifier, full name, reference URL, OSI / FSF markers |
| Legal form (`type=legal_form`) | ISO 20275 ELF code, local names, abbreviations (e.g. GmbH), country |
| Top-level domain (`type=tld`) | the ending (e.g. `.de`) and its kind (generic, country-code …) |

## JSON API

Base URL: `https://rytify.com`

| Request | Returns |
|---|---|
| `GET /api/profile` | Same answer as the MCP tool `get_profile` (parameters below) |
| `GET /api/ask?q=capital of Germany` | Best matching facts for a question |
| `GET /api/atom/{id}` | One fact with all versions and reviews |

### Parameters of `get_profile` / `/api/profile`

Give at least one of `subject`, `lei`, `domain` or `code`.

| Parameter | Example | Notes |
|---|---|---|
| `subject` | `SAP`, `Germany`, `USDC`, `ab-volvo` | Name, symbol or slug. A slug (from `candidates` or `entity.slug`) picks exactly one subject. |
| `lei` | `529900D6BF99LW9R2E68` | Legal Entity Identifier, 20 characters. |
| `domain` | `sap.com` | Domain of the official website. |
| `jurisdiction` | `DE`, `Germany` | Optional. Narrows the result when several subjects have exactly the same name. It does not narrow partial matches: for those, use a slug, LEI or domain. |
| `code` | `EUR`, `Apache-2.0`, `2HBR`, `.de` | A code from an official reference list. Searches only the reference lists. |
| `type` | `currency`, `license`, `legal_form`, `tld` | Optional with `code`: which list the code belongs to. With `type` you get exactly one match. A full domain such as `siemens.com` is always read as a company website, never as a top-level domain. |
| `detail` | `short`, `full` | Optional. `short` (default) uses few tokens; `full` adds statements, verbatim quotes, dates and fact ids. |

## Examples

| Folder | Shows |
|---|---|
| [examples/curl](examples/curl) | The API from the command line |
| [examples/python](examples/python) | Profile lookup with handling of ambiguous names (standard library only) |
| [examples/javascript](examples/javascript) | The same in Node.js / browser `fetch` |
| [examples/mcp-raw](examples/mcp-raw) | Calling the MCP server directly over HTTP (JSON-RPC), no SDK |
| [examples/langchain](examples/langchain) | rytify as a LangChain tool (REST or MCP adapter) |
| [examples/llamaindex](examples/llamaindex) | rytify as a LlamaIndex tool |
| [examples/n8n](examples/n8n) | An n8n workflow with an HTTP Request node |

## How to read the answers

Every fact has a `trust` level:

| trust | Meaning | How your agent should use it |
|---|---|---|
| `confirmed` | Two independent routes agree, or the fact is directly provable (e.g. an official register or a blockchain). | Use it as a fact. |
| `likely` | One good source; a second independent route is still missing. | Use it, but say so. |
| `disputed` | Sources contradict each other. | Do not state it as a fact. |
| `warning` | A documented warning sign, stated neutrally with its source. | Mention it neutrally with the source. |
| `unsourced` | No usable source yet. | Not a fact. |

Good practice for agents:

1. **Never guess on `ambiguous`.** If `get_profile` answers `resolution.status = "ambiguous"`, ask the user, or call again with the `slug` of one candidate, a `lei` or a `domain`. "Volvo", for example, matches several companies.
2. **Cite.** Show the `source` of a fact and the rytify page (`entity.page` or `meta.cite`).
3. **Respect `alerts`.** For example `possibly_outdated` on an office holder means: check that the person is still in office.

## Terms and fair use

- The **code** in this repository is MIT licensed (see [LICENSE](LICENSE)).
- The **data** returned by rytify is **not** covered by the MIT license. It falls under the rytify terms of use: https://rytify.com/terms. Answers name the license in the field `license`.
- In short: you may use and cite individual facts, also commercially and in AI answers, with the credit "rytify" and a link to the page given in the answer. Bulk extraction, mirroring the database or using it as a training dataset is not allowed without a license.
- Questions are free. Downloading whole topics or single facts has a fair daily limit per user. A free key raises it: https://rytify.com/agents#key (send it as header `x-rytify-key`).
- Please identify your client with a descriptive `User-Agent`.

## Feedback

- Found a wrong fact? Report it with a source: https://rytify.com/report
- Problems with these examples or ideas for new integrations: [open an issue](../../issues/new/choose).
