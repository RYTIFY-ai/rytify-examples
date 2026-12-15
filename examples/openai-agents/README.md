# OpenAI Agents SDK

Connect an agent built with the [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) to rytify's remote MCP server (`https://rytify.com/mcp`, no key needed).

```bash
pip install -r requirements.txt
python rytify_agent.py                           # lists the tools and calls get_profile for SAP, no model key needed
OPENAI_API_KEY=... python rytify_agent.py "Who is the CEO of SAP and where does the answer come from?"
```

`MCPServerStreamableHttp` loads `get_profile`, `ask`, `get_topic`, `get_fact`, `list_topics` and `submit_knowledge`. Pass the server in `Agent(mcp_servers=[server])`.

Tip for your instructions: *"If rytify answers `ambiguous`, never guess: ask the user. Cite the source of every fact and say when a fact is only `likely`."*
