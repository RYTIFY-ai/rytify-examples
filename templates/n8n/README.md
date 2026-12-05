# n8n templates

Ready-to-import n8n workflows (**Workflows → Import from file**).

| File | What it does | Credentials |
| --- | --- | --- |
| [`enrich-company-list.json`](enrich-company-list.json) | Enriches a list of companies (name, LEI or website domain) with verified facts: legal name, legal form, LEI, headquarters, website, industry, parent. Every value comes with its trust level and source link. Ambiguous names and unknown companies go to a separate "Needs review" output with a ready-made question instead of a guess. | none |
| [`company-facts-agent-mcp.json`](company-facts-agent-mcp.json) | Chat agent that answers company questions through the rytify MCP server (`https://rytify.com/mcp`), cites sources and asks back when a name is ambiguous. | an LLM (OpenAI by default) |

Tested with n8n 2.x (import and run). The MCP agent needs n8n 1.104 or newer.
