"""rytify as MCP tools for a CrewAI agent.

Usage:
    python rytify_crew.py            # no model key: loads the MCP tools and calls get_profile directly
    ANTHROPIC_API_KEY=... python rytify_crew.py "Who is the CEO of SAP?"   # full crew run

Data returned by rytify is governed by https://rytify.com/terms.
"""
import json
import os
import sys

from crewai import Agent, Crew, Task
from crewai_tools import MCPServerAdapter

MCP_URL = os.environ.get("RYTIFY_MCP_URL", "https://rytify.com/mcp")
SERVER = {"url": MCP_URL, "transport": "streamable-http", "headers": {"User-Agent": "rytify-examples/1.0"}}


def main(question):
    with MCPServerAdapter(SERVER, connect_timeout=60) as tools:
        print("Tools:", [t.name for t in tools])

        if question and (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("OPENAI_API_KEY")):
            checker = Agent(
                role="Fact checker",
                goal="Answer checkable facts using rytify and cite the source of every fact.",
                backstory=(
                    "You only state facts that rytify returns. If rytify answers 'ambiguous' you ask the user "
                    "instead of guessing, you say when a fact is only 'likely', and you never give investment advice."
                ),
                tools=tools,
                llm=os.environ.get("CREWAI_MODEL", "anthropic/claude-sonnet-5-5"),
            )
            task = Task(description=question, expected_output="A short answer with sources.", agent=checker)
            print(Crew(agents=[checker], tasks=[task]).kickoff())
            return

        # No model key: call the tool directly.
        get_profile = next(t for t in tools if t.name == "get_profile")
        profile = json.loads(get_profile.run(subject="SAP"))
        print(profile["resolution"]["status"], "-", profile["entity"]["name"], "-", profile["meta"]["cite"])


if __name__ == "__main__":
    main(" ".join(sys.argv[1:]))
