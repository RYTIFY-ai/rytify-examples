# n8n

Import [`rytify-profile.json`](rytify-profile.json) (**Workflows → Import from file**). It contains:

1. A **Manual Trigger**
2. A **Set** node with the subject to look up (`SAP`)
3. An **HTTP Request** node: `GET https://rytify.com/api/profile?subject={{ $json.subject }}`
4. A **Code** node that keeps only `confirmed` facts and stops if the name is ambiguous

No credentials are needed. In an AI Agent workflow you can instead add the **MCP Client Tool** node with the endpoint `https://rytify.com/mcp` (transport: HTTP Streamable).
