// rytify as MCP tools for the Vercel AI SDK.
//
// Usage:
//   node rytify-agent.mjs            // no model key: lists tools, calls get_profile directly
//   ANTHROPIC_API_KEY=... node rytify-agent.mjs "Who is the CEO of SAP?"   // full run
//
// Data returned by rytify is governed by https://rytify.com/terms.
import { generateText, isStepCount } from "ai";
import { createMCPClient } from "@ai-sdk/mcp";

const MCP_URL = process.env.RYTIFY_MCP_URL ?? "https://rytify.com/mcp";
const question = process.argv.slice(2).join(" ");

const client = await createMCPClient({
  transport: { type: "http", url: MCP_URL, headers: { "User-Agent": "rytify-examples/1.0" } },
});

try {
  const tools = await client.tools();
  console.log("Tools:", Object.keys(tools));

  if (question && process.env.ANTHROPIC_API_KEY) {
    const { anthropic } = await import("@ai-sdk/anthropic");
    const { text } = await generateText({
      model: anthropic(process.env.AI_MODEL ?? "claude-sonnet-5-5"),
      system:
        "Answer checkable facts with the rytify tools. If rytify answers 'ambiguous', never guess: ask the user. " +
        "Cite the source of every fact, say when a fact is only 'likely', and do not give investment advice.",
      tools,
      stopWhen: isStepCount(5),
      prompt: question,
    });
    console.log(text);
  } else {
    // No model key: call the tool directly through the same MCP client.
    const result = await tools.get_profile.execute({ subject: "SAP" }, { toolCallId: "check", messages: [] });
    const profile = JSON.parse(result.content[0].text);
    console.log(profile.resolution.status, "-", profile.entity.name, "-", profile.meta.cite);
  }
} finally {
  await client.close();
}
