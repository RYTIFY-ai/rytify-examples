# rytify examples

**rytify is the verified memory for AI.** It gives AI agents facts with a source, a date and a trust level, on all kinds of topics: companies, countries, cities and more. Companies are the current focus.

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

You get the company's identity (legal name, LEI, official website …) and its key facts. Each fact carries a `trust` level, a `source` with a verbatim `quote`, a date and a link you can cite.

## Connect an MCP client

MCP server address (Streamable HTTP, no authentication):

```
https://rytify.com/mcp
```

| Client | Guide |
|---|---|
| Claude (claude.ai and desktop app) | [clients/claude.md](clients/claude.md) |
| Claude Code | [clients/claude-code.md](clients/claude-code.md) |
| Cursor | [clients/cursor.md](clients/cursor.md) |
| VS Code (GitHub Copilot agent mode) | [clients/vscode.md](clients/vscode.md) |
| Other MCP clients | [clients/other.md](clients/other.md) |

### Tools

| Tool | What it does |
|---|---|
| `get_profile` | Identity and key facts of a subject in one call. Find it by name (`subject`), `lei` or `domain`. Answers `exact`, `ambiguous` or `not_found`. |
| `ask` | Search facts by question or keywords, e.g. "capital of Germany". |
| `get_topic` | All current facts about one subject. |
| `get_fact` | One fact with its evidence chain, versions and review history. |
| `list_topics` | Overview of knowledge areas and subjects. |
| `submit_knowledge` | Suggest a missing fact or a correction with a public source. It goes into quarantine and is only published after review. |

## Use the JSON API

| Request | Returns |
|---|---|
| `GET /api/profile?subject=SAP` (or `?lei=…`, `?domain=…`) | Same answer as the MCP tool `get_profile` |
| `GET /api/ask?q=capital of Germany` | Best matching facts for a question |
| `GET /api/atom/{id}` | One fact with all versions and reviews |

Base URL: `https://rytify.com`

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
| `confirmed` | Two independent routes agree, or the fact is directly provable (e.g. an official register). | Use it as a fact. |
| `likely` | One good source; a second independent route is still missing. | Use it, but say so. |
| `disputed` | Sources contradict each other. | Do not state it as a fact. |
| `warning` | A documented warning sign, stated neutrally with its source. | Mention it neutrally with the source. |
| `unsourced` | No usable source yet. | Not a fact. |

Good practice for agents:

1. **Never guess on `ambiguous`.** If `get_profile` answers `resolution.status = "ambiguous"`, ask the user, or call again with `lei`, `domain`, `jurisdiction` or the `slug` of one candidate. "Volvo", for example, matches several companies.
2. **Cite.** Show the `source` of a fact and the rytify page (`page` or `meta.cite`).
3. **Respect `alerts`.** For example `possibly_outdated` on an office holder means: check that the person is still in office.

## Terms and fair use

- The **code** in this repository is MIT licensed (see [LICENSE](LICENSE)).
- The **data** returned by rytify is **not** covered by the MIT licence. It falls under the rytify terms of use: https://rytify.com/terms. Answers name the licence in the field `license`.
- In short: you may use and cite individual facts, also commercially and in AI answers, with the credit "rytify" and a link to the page given in the answer. Bulk extraction, mirroring the database or using it as a training dataset is not allowed without a licence.
- Questions are free. Downloading whole topics or single facts has a fair daily limit per user. A free key raises it: https://rytify.com/agents#key (send it as header `x-rytify-key`).
- Please identify your client with a descriptive `User-Agent`.

## Feedback

- Found a wrong fact? Report it with a source: https://rytify.com/report
- Problems with these examples or ideas for new integrations: [open an issue](../../issues/new/choose).
