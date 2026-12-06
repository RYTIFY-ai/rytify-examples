# Installing rytify in Cline

rytify is a remote MCP server. There is nothing to download, build or run locally, and no API key is required.

1. Open Cline's MCP settings file (`cline_mcp_settings.json`, via the MCP Servers icon → "Configure MCP Servers").
2. Add this entry inside `mcpServers` (keep any servers that are already there):

```json
{
  "mcpServers": {
    "rytify": {
      "type": "streamableHttp",
      "url": "https://rytify.com/mcp",
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

3. Save the file. Cline connects automatically; the server should show the tools `get_profile`, `ask`, `get_topic`, `get_fact`, `list_topics` and `submit_knowledge`.

## Check that it works

Ask Cline: "Use rytify to look up the LEI of SAP and show the trust level of the fact." It should call `get_profile` and answer `529900D6BF99LW9R2E68` with the source GLEIF.

## Notes

- No API key. An optional free key can be sent as header `x-rytify-key` (see https://rytify.com/agents#key); it only raises the daily limit.
- All tools except `submit_knowledge` are read-only. `submit_knowledge` only sends a suggestion into review; it never changes published facts.
- If the connection fails, check that your network allows HTTPS to `rytify.com`. Older Cline versions without `streamableHttp` can use the bridge `npx -y mcp-remote https://rytify.com/mcp` as a local (stdio) server.
- Facts with sources only. No investment, medical or legal advice, no prices. Terms: https://rytify.com/terms
