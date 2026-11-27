"""Load all rytify MCP tools into LangChain. Requires: pip install langchain-mcp-adapters

Data returned by rytify is governed by https://rytify.com/terms.
"""
import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient


async def main():
    client = MultiServerMCPClient({
        "rytify": {"transport": "streamable_http", "url": "https://rytify.com/mcp"},
    })
    tools = await client.get_tools()
    print("Tools:", [t.name for t in tools])

    get_profile = next(t for t in tools if t.name == "get_profile")
    print(await get_profile.ainvoke({"lei": "529900D6BF99LW9R2E68"}))
    # Hand `tools` to your agent, e.g. langgraph.prebuilt.create_react_agent(model, tools)


if __name__ == "__main__":
    asyncio.run(main())
