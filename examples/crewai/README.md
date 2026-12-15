# CrewAI

Give a [CrewAI](https://docs.crewai.com/) agent the rytify MCP tools (`https://rytify.com/mcp`, no key needed).

```bash
pip install -r requirements.txt
python rytify_crew.py                            # loads the tools and calls get_profile for SAP, no model key needed
ANTHROPIC_API_KEY=... python rytify_crew.py "Who is the CEO of SAP and where does the answer come from?"
```

`MCPServerAdapter` with `transport: "streamable-http"` turns each MCP tool into a CrewAI tool. Set `CREWAI_MODEL` to use another model, e.g. `openai/gpt-5`.

Tip for your agent's backstory: *"If rytify answers `ambiguous`, never guess: ask the user. Cite the source of every fact and say when a fact is only `likely`."*
