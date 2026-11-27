# VS Code (GitHub Copilot agent mode)

Create `.vscode/mcp.json` in your workspace:

```json
{
  "servers": {
    "rytify": {
      "type": "http",
      "url": "https://rytify.com/mcp"
    }
  }
}
```

The same snippet is in [`vscode-mcp.json`](vscode-mcp.json). Start the server from the file (VS Code shows a **Start** link above it), then open Copilot Chat in **Agent** mode and enable the rytify tools.

Example prompt:

> Use rytify: what is the capital of Germany, and how confident is that fact?
