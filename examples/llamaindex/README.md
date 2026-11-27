# LlamaIndex

```bash
pip install llama-index-core
python rytify_tools.py
```

`rytify_tools.py` wraps the rytify REST API as `FunctionTool`s. Pass `TOOLS` to any LlamaIndex agent, e.g. `FunctionAgent(tools=TOOLS, llm=...)`.

Prefer MCP? `pip install llama-index-tools-mcp` and use `BasicMCPClient("https://rytify.com/mcp")` with `McpToolSpec` to load all rytify tools.
