"""rytify as an MCP toolset for Pydantic AI.

Usage:
    python rytify_agent.py            # no model key: runs the agent with Pydantic AI's offline TestModel
    ANTHROPIC_API_KEY=... python rytify_agent.py "Who is the CEO of SAP?"   # real model (any provider works)

Data returned by rytify is governed by https://rytify.com/terms.
"""
import asyncio
import os
import sys

from pydantic_ai import Agent
from pydantic_ai.mcp import MCPToolset
from pydantic_ai.models.test import TestModel

MCP_URL = os.environ.get("RYTIFY_MCP_URL", "https://rytify.com/mcp")
INSTRUCTIONS = (
    "Answer checkable facts with the rytify tools. If rytify answers 'ambiguous', never guess: ask the user. "
    "Cite the source of every fact, say when a fact is only 'likely', and do not give investment advice."
)


async def main(question):
    toolset = MCPToolset(MCP_URL, headers={"User-Agent": "rytify-examples/1.0"})
    model = os.environ.get("PYDANTIC_AI_MODEL", "anthropic:claude-sonnet-5-5")
    if question and (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("OPENAI_API_KEY")):
        agent = Agent(model, instructions=INSTRUCTIONS, toolsets=[toolset])
        result = await agent.run(question)
        print(result.output)
        return

    # Offline: TestModel calls every tool once with generated arguments, so this checks the MCP wiring only.
    agent = Agent(TestModel(call_tools=["get_profile"]), toolsets=[toolset])
    result = await agent.run("Look up SAP")
    calls = [p for m in result.all_messages() for p in m.parts if p.part_kind == "tool-call"]
    returns = [p for m in result.all_messages() for p in m.parts if p.part_kind == "tool-return"]
    print("Tool calls:", [c.tool_name for c in calls])
    print("Tool result received:", bool(returns))


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:])))
