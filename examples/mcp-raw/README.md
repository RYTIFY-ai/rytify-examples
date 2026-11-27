# MCP over plain HTTP (no SDK)

rytify's MCP server is stateless Streamable HTTP: you `POST` a JSON-RPC message to `https://rytify.com/mcp` and get JSON back. This is what MCP clients do under the hood.

```bash
# 1. Handshake (optional for rytify, but clients always do it)
curl -s https://rytify.com/mcp \
  -H 'content-type: application/json' -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"my-agent","version":"1.0"}}}'

# 2. List tools
curl -s https://rytify.com/mcp \
  -H 'content-type: application/json' -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'

# 3. Call a tool
curl -s https://rytify.com/mcp \
  -H 'content-type: application/json' -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_profile","arguments":{"lei":"529900D6BF99LW9R2E68"}}}'
```

The tool result is in `result.content[0].text` as a JSON string.

`mcp_call.py` does the same in Python (standard library only):

```bash
python mcp_call.py get_profile '{"subject":"Siemens"}'
python mcp_call.py ask '{"query":"capital of France","limit":3}'
```
