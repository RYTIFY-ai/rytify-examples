# Claude (claude.ai and desktop app)

1. Open **Settings → Connectors**.
2. Choose **Add custom connector**.
3. Name: `rytify`, URL: `https://rytify.com/mcp`
4. Save. No sign-in is needed.

Then ask Claude, for example:

> Use rytify to get the verified profile of Siemens. Cite the sources.

## Alternative: config file (desktop app)

If your desktop app version does not offer custom connectors, you can bridge the remote server with [`mcp-remote`](https://www.npmjs.com/package/mcp-remote) (needs Node.js). Add this to `claude_desktop_config.json` and restart the app:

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

The same snippet is in [`claude_desktop_config.json`](claude_desktop_config.json).
