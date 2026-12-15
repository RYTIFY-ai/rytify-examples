# Pydantic AI

Give a [Pydantic AI](https://ai.pydantic.dev/) agent the rytify MCP tools (`https://rytify.com/mcp`, no key needed).

```bash
pip install -r requirements.txt
python rytify_agent.py                           # offline wiring check with Pydantic AI's TestModel, no model key
ANTHROPIC_API_KEY=... python rytify_agent.py "Who is the CEO of SAP and where does the answer come from?"
```

`MCPToolset(url)` is passed as `toolsets=[...]`. Set `PYDANTIC_AI_MODEL` to use another model, e.g. `openai:gpt-5`.

Tip for your instructions: *"If rytify answers `ambiguous`, never guess: ask the user. Cite the source of every fact and say when a fact is only `likely`."*
