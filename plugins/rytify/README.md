# rytify

rytify gives Claude facts it can cite: companies, universities, species, human genes, airports, countries, cities and official codes. Each fact has a source, a date and a trust level. If a name fits several subjects, rytify says so instead of guessing.

## What is in the plugin

- **The rytify MCP server** (`https://rytify.com/mcp`). It is free and needs no account or API key.
- **`check-company-list`**: checks a list of companies and returns the legal name, LEI, LEI status, headquarters and parent of each one, plus the entries that need a decision.
- **`fact-check-draft`**: goes through a text and marks each checkable statement as supported, probably right, contradicted, conflicting or not checked, with the source.

## Install

In Claude Code:

```bash
/plugin marketplace add RYTIFY-ai/rytify-examples
/plugin install rytify@rytify
```

## Try it

- "Get the legal name, LEI and headquarters of these suppliers: Siemens AG, SAP SE, Delta."
- "Fact-check this paragraph: SAP is based in Munich and was founded in 1972."
- "Is Bitpanda in the EU crypto-asset register?"

## What it sends and runs

The plugin runs no local code and has no hooks. Claude sends the lookups it makes (a name, an LEI, a domain or a short question) to rytify.com. The `submit_knowledge` tool sends a suggested fact and its source link, and should only be used when you ask for it. How rytify handles requests is described in the [privacy policy](https://rytify.com/privacy).

## Limits

rytify does not know every company, and a missing entry says nothing about a company. There is a daily fair-use limit, and bulk extraction is not allowed ([terms](https://rytify.com/terms)). rytify has no prices and gives no investment, medical or legal advice.

## Help

Report a wrong fact at [rytify.com/report](https://rytify.com/report). Report a problem with the plugin in the [GitHub issues](https://github.com/RYTIFY-ai/rytify-examples/issues).

The plugin files are under the MIT License. The data is under the [rytify terms](https://rytify.com/terms).
