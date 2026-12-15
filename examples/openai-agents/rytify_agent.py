"""rytify as an MCP server for the OpenAI Agents SDK.

Usage:
    python rytify_agent.py            # no model needed: lists tools, calls get_profile
    OPENAI_API_KEY=... python rytify_agent.py "Who is the CEO of SAP?"   # full agent run

Data returned by rytify is governed by https://rytify.com/terms.
"""
import asyncio
import json
import os
import sys

from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp

MCP_URL = os.environ.get("RYTIFY_MCP_URL", "https://rytify.com/mcp")
INSTRUCTIONS = (
    "Answer checkable facts about companies, countries, cities and similar subjects with the rytify tools. "
    "If rytify answers 'ambiguous', never guess: ask the user. "
    "Cite the source of every fact, say when a fact is only 'likely', and do not give investment advice."
)


async def main(question):
    async with MCPServerStreamableHttp(
        name="rytify",
        params={"url": MCP_URL, "headers": {"User-Agent": "rytify-examples/1.0"}},
        cache_tools_list=True,
    ) as server:
        tools = await server.list_tools()
        print("Tools:", [t.name for t in tools])

        if question and os.environ.get("OPENAI_API_KEY"):
            agent = Agent(name="Fact checker", instructions=INSTRUCTIONS, mcp_servers=[server])
            result = await Runner.run(agent, question)
            print(result.final_output)
            return

        # No model key: call the tool directly through the same MCP connection.
        result = await server.call_tool("get_profile", {"subject": "SAP"})
        profile = json.loads(result.content[0].text)
        print(profile["resolution"]["status"], "-", profile["entity"]["name"], "-", profile["meta"]["cite"])


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:])))
