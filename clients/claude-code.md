# Claude Code

```bash
claude mcp add --transport http rytify https://rytify.com/mcp
```

Check that it is connected:

```bash
claude mcp list
```

Then ask, for example:

> Which company has the LEI 529900D6BF99LW9R2E68? Use rytify and show the trust level of each fact.

To share the server with your team, add it to the project's `.mcp.json` instead:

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

## As a plugin

This repository is also a Claude Code plugin marketplace. Inside Claude Code:

```bash
/plugin marketplace add RYTIFY-ai/rytify-examples
/plugin install rytify@rytify
```

The plugin adds the MCP server above and two skills: `check-company-list` (legal name, LEI, LEI status and headquarters for a list of companies) and `fact-check-draft` (checks the statements in a text and shows the source of each). It runs no local code.
