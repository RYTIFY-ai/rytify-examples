# langchain-rytify

LangChain tools for [rytify](https://rytify.com), the verified memory for AI. Every fact comes with a trust level (`confirmed`, `likely`, `disputed`), a source link and a date. Companies are covered best (legal name, legal form, LEI and LEI status, headquarters, official website, parent), with facts from official registers such as GLEIF and SEC EDGAR. When rytify has no verified data or a name is ambiguous, it says so instead of guessing.

No API key and no sign-up are needed.

## Installation

```bash
pip install -U langchain-rytify
```

## Tools

| Tool | Name | What it does |
| --- | --- | --- |
| `RytifyProfileTool` | `rytify_get_profile` | Identity and key facts of a subject by name, LEI or website domain |
| `RytifySearchTool` | `rytify_search` | Search verified facts by question or keywords |
| `RytifyFactTool` | `rytify_get_fact` | One fact with its evidence chain, versions and review history |

`get_rytify_tools()` returns all three.

## Usage

```python
from langchain_rytify import RytifyProfileTool

tool = RytifyProfileTool()
print(tool.invoke({"subject": "SAP"}))
# {"resolution": {"status": "exact", ...}, "answer": "SAP (company) – legal name: SAP SE [GLEIF]; ...", ...}

RytifyProfileTool(detail="full").invoke({"subject": "Siemens", "jurisdiction": "DE"})  # adds quotes, dates, fact ids
```

### In an agent

```python
from langchain.agents import create_agent
from langchain_rytify import get_rytify_tools

agent = create_agent(
    model="anthropic:claude-sonnet-5-5",
    tools=get_rytify_tools(),
    system_prompt=(
        "Answer questions about companies with the rytify tools. Cite the source of every fact. "
        "If rytify says 'ambiguous' or 'not_found', ask the user instead of guessing."
    ),
)
result = agent.invoke({"messages": [{"role": "user", "content": "What is the LEI of SAP?"}]})
print(result["messages"][-1].content)
```

### Handling ambiguous names

```python
import json
data = json.loads(RytifyProfileTool().invoke({"subject": "Continental"}))
data["resolution"]["status"]   # "ambiguous"
data["ask_user"]               # "Which one do you mean: Continental AG (Hannover, Germany), ..."
```

## Prefer MCP?

rytify is also a remote MCP server at `https://rytify.com/mcp` (Streamable HTTP, no key). With `langchain-mcp-adapters` you can load the same tools over MCP. See the [examples repository](https://github.com/RYTIFY-ai/rytify-examples).

## Limits and terms

Free with fair-use rate limits. Facts with sources only: no prices, no investment, medical or legal advice. Data terms: [rytify.com/terms](https://rytify.com/terms). Code: MIT.
