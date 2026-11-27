# Other MCP clients

rytify speaks MCP over **Streamable HTTP** at:

```
https://rytify.com/mcp
```

- No authentication. An optional free key can be sent as header `x-rytify-key` (https://rytify.com/agents#key).
- Stateless: every JSON-RPC request is answered directly with JSON.
- Most clients accept a config like this:

```json
{
  "mcpServers": {
    "rytify": {
      "type": "http",
      "url": "https://rytify.com/mcp"
    }
  }
}
```

If your client only supports local (stdio) servers, bridge it with [`mcp-remote`](https://www.npmjs.com/package/mcp-remote):

```json
{
  "mcpServers": {
    "rytify": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://rytify.com/mcp"]
    }
  }
}
```

To see what the protocol looks like on the wire, try [examples/mcp-raw](../examples/mcp-raw).
