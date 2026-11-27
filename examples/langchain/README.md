# LangChain

Two ways to give a LangChain agent access to rytify.

## A. Plain tool over the REST API (`rytify_tool.py`)

```bash
pip install langchain-core
python rytify_tool.py
```

`rytify_profile` and `rytify_ask` are ordinary `@tool` functions. Pass them to any LangChain or LangGraph agent, e.g. `create_react_agent(model, [rytify_profile, rytify_ask])`.

## B. All MCP tools via the MCP adapter (`mcp_adapter.py`)

```bash
pip install langchain-mcp-adapters
python mcp_adapter.py
```

This loads `get_profile`, `ask`, `get_topic`, `get_fact`, `list_topics` and `submit_knowledge` straight from `https://rytify.com/mcp`.

Tip for your system prompt: *"If rytify answers `ambiguous`, never guess: ask the user. Cite the source of every fact and say when a fact is only `likely`."*
