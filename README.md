# rytify examples

**rytify is the verified memory for AI.** It gives AI agents facts with a source, a date and a trust level, on all kinds of topics: companies, countries, cities, crypto assets and more. Companies are the current focus.

This repository shows how to connect rytify to your AI tools in a few minutes, through the **MCP server** or the plain **JSON API**. No key and no sign-up are needed for asking questions.

- Website: https://rytify.com
- Setup guide for agents: https://rytify.com/agents
- Short guide for language models: https://rytify.com/llms.txt
- How facts are collected and reviewed: https://rytify.com/methodology
- Terms of use: https://rytify.com/terms

> rytify is in early access. Facts with sources only. No investment, medical or legal advice, no prices.

## Try it in five seconds

```bash
curl "https://rytify.com/api/profile?subject=SAP"
```

You get the company's identity (legal name, LEI, official website …) and its key facts. Each fact carries a `trust` level, a `source` with a verbatim `quote`, a date and a page you can cite.

<details>
<summary>Example response (shortened, live data from 27 Nov 2026)</summary>

```json
{
  "resolution": { "status": "exact", "matched_by": "slug", "candidates": [] },
  "entity": { "name": "SAP", "kind": "company", "slug": "sap", "galaxy": "finance",
              "page": "https://rytify.com/knowledge/finance/sap" },
  "identifiers": { "lei": "529900D6BF99LW9R2E68", "wikidata": "Q552581", "official_website": "https://www.sap.com/" },
  "identifier_trust": { "lei": "confirmed", "official_website": "confirmed", "wikidata": "source_reference" },
  "facts": {
    "legal_name": {
      "value": "SAP SE",
      "trust": "confirmed",
      "statement": "The legal name of the company is SAP SE.",
      "source": { "name": "GLEIF (Global LEI Index)",
                  "url": "https://search.gleif.org/#/record/529900D6BF99LW9R2E68",
                  "quote": "legal name: SAP SE" },
      "as_of": "2026-11-25",
      "fact_id": "9a0619a2-3588-4ee7-8ac7-a5adb3330026"
    },
    "headquarters": {
      "value": "Walldorf, Germany",
      "trust": "confirmed",
      "statement": "The company is headquartered in Walldorf, Germany.",
      "source": { "name": "Wikidata Q552581", "url": "https://www.wikidata.org/wiki/Q552581",
                  "quote": "headquarters location (P159): Walldorf" },
      "as_of": "2026-11-27",
      "fact_id": "bbd9999e-2098-4bb6-b515-dd6851d04388"
    },
    "ceo": {
      "value": "Christian Klein",
      "trust": "likely",
      "statement": "Christian Klein has been chief executive officer of the company since October 2019.",
      "source": { "name": "Wikidata Q552581", "url": "https://www.wikidata.org/wiki/Q552581",
                  "quote": "chief executive officer (P169): Christian Klein (since October 2019)" },
      "as_of": "2026-11-27",
      "fact_id": "cd24c6c0-adc9-4f6c-96af-b123f4f8bdf3"
    }
  },
  "not_yet_verified": ["lei_status", "chair", "parent"],
  "alerts": [
    { "type": "possibly_outdated", "field": "ceo",
      "note": "Office holder not confirmed by two routes; check that the person is still in office.",
      "fact_id": "cd24c6c0-adc9-4f6c-96af-b123f4f8bdf3" }
  ],
  "facts_total": 12,
  "meta": {
    "cite": "Source: rytify (https://rytify.com/knowledge/finance/sap)",
    "follow_up": "get_fact(fact_id) returns a fact with its full evidence chain and review history.",
    "disclaimer": "Facts with sources only. No investment, medical or legal advice. No prices."
  }
}
```

Facts change as rytify re-checks them; always read the live answer.
</details>

## Connect in one minute

MCP server address (Streamable HTTP, no authentication): `https://rytify.com/mcp`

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
or a crypto asset (official links, on-chain contract functions), call the rytify tool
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

## JSON API

Base URL: `https://rytify.com`

| Request | Returns |
|---|---|
| `GET /api/profile` | Same answer as the MCP tool `get_profile` (parameters below) |
| `GET /api/ask?q=capital of Germany` | Best matching facts for a question |
| `GET /api/atom/{id}` | One fact with all versions and reviews |

### Parameters of `get_profile` / `/api/profile`

Give at least one of `subject`, `lei` or `domain`.

| Parameter | Example | Notes |
|---|---|---|
| `subject` | `SAP`, `Germany`, `USDC`, `ab-volvo` | Name, symbol or slug. A slug (from `candidates` or `entity.slug`) picks exactly one subject. |
| `lei` | `529900D6BF99LW9R2E68` | Legal Entity Identifier, 20 characters. |
| `domain` | `sap.com` | Domain of the official website. |
| `jurisdiction` | `DE`, `Germany` | Optional. Narrows the result when several subjects have exactly the same name. It does not narrow partial matches: for those, use a slug, LEI or domain. |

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
