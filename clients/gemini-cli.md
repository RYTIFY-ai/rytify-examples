# Gemini CLI

This repository is a Gemini CLI extension. Install it with:

```bash
gemini extensions install https://github.com/RYTIFY-ai/rytify-examples
```

It adds the rytify MCP server (`https://rytify.com/mcp`, Streamable HTTP, no key) and a short context file ([GEMINI.md](../GEMINI.md)) that tells Gemini when to look facts up and how to cite them.

Without the extension, add the server to `~/.gemini/settings.json` yourself:

```json
{
  "mcpServers": {
    "rytify": { "httpUrl": "https://rytify.com/mcp" }
  }
}
```

or run `gemini mcp add --transport http rytify https://rytify.com/mcp`.

Check with `/mcp` inside Gemini CLI, then ask, for example:

> Which company has the LEI 529900D6BF99LW9R2E68? Use rytify and show the trust level of each fact.
