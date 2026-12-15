# Mastra

Give a [Mastra](https://mastra.ai/) agent the rytify MCP tools (`https://rytify.com/mcp`, no key needed).

```bash
npm install
npm start                                        # lists the tools and calls get_profile for SAP, no model key needed
ANTHROPIC_API_KEY=... node rytify-agent.mjs "Who is the CEO of SAP and where does the answer come from?"
```

`MCPClient.listTools()` returns the tools with the server name as prefix (`rytify_get_profile`, `rytify_ask`, ...). Pass them as `tools` to an `Agent`. Set `MASTRA_MODEL` to use another model, e.g. `openai/gpt-5`.

Tip for your instructions: *"If rytify answers `ambiguous`, never guess: ask the user. Cite the source of every fact and say when a fact is only `likely`."*
