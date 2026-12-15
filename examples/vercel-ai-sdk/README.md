# Vercel AI SDK

Use the rytify MCP tools (`https://rytify.com/mcp`, no key needed) with the [Vercel AI SDK](https://ai-sdk.dev/).

```bash
npm install
npm start                                        # lists the tools and calls get_profile for SAP, no model key needed
ANTHROPIC_API_KEY=... node rytify-agent.mjs "Who is the CEO of SAP and where does the answer come from?"
```

`createMCPClient` with an `http` transport returns the rytify tools in the format `generateText` / `streamText` expect. Set `AI_MODEL` to use another Anthropic model, or swap in any other provider.

Tip for your system prompt: *"If rytify answers `ambiguous`, never guess: ask the user. Cite the source of every fact and say when a fact is only `likely`."*
