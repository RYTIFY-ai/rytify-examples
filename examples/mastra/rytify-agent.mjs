// rytify as MCP tools for a Mastra agent.
//
// Usage:
//   node rytify-agent.mjs            // no model key: lists tools, calls get_profile directly
//   ANTHROPIC_API_KEY=... node rytify-agent.mjs "Who is the CEO of SAP?"   // full agent run
//
// Data returned by rytify is governed by https://rytify.com/terms.
import { MCPClient } from "@mastra/mcp";
import { Agent } from "@mastra/core/agent";

const MCP_URL = process.env.RYTIFY_MCP_URL ?? "https://rytify.com/mcp";
const question = process.argv.slice(2).join(" ");

const mcp = new MCPClient({
  servers: {
    rytify: { url: new URL(MCP_URL), requestInit: { headers: { "User-Agent": "rytify-examples/1.0" } } },
  },
});

try {
  const tools = await mcp.listTools(); // names look like "rytify_get_profile"
  console.log("Tools:", Object.keys(tools));

  if (question && process.env.ANTHROPIC_API_KEY) {
    const agent = new Agent({
      id: "fact-checker",
      name: "Fact checker",
      instructions:
        "Answer checkable facts with the rytify tools. If rytify answers 'ambiguous', never guess: ask the user. " +
        "Cite the source of every fact, say when a fact is only 'likely', and do not give investment advice.",
      model: process.env.MASTRA_MODEL ?? "anthropic/claude-sonnet-5-5",
      tools,
    });
    const result = await agent.generate(question);
    console.log(result.text);
  } else {
    // No model key: call the tool directly.
    const result = await tools.rytify_get_profile.execute({ subject: "SAP" });
    // Depending on the Mastra version the text is returned as `content[0].text`, `result` or a plain string.
    const raw = result?.content?.[0]?.text ?? result?.result ?? result;
    const profile = typeof raw === "string" ? JSON.parse(raw) : raw;
    console.log(profile.resolution.status, "-", profile.entity.name, "-", profile.meta.cite);
  }
} finally {
  await mcp.disconnect();
}
