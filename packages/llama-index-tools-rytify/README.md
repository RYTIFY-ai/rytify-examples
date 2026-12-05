# llama-index-tools-rytify

LlamaIndex tool spec for [rytify](https://rytify.com), the verified memory for AI. Every fact comes with a trust level (`confirmed`, `likely`, `disputed`), a source link and a date. Companies are covered best (legal name, legal form, LEI, headquarters, official website, parent), with facts from official registers such as GLEIF and SEC EDGAR. When rytify has no verified data or a name is ambiguous, it says so instead of guessing.

No API key and no sign-up are needed.

```bash
pip install llama-index-tools-rytify
```

## Usage

```python
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.openai import OpenAI
from llama_index.tools.rytify import RytifyToolSpec

agent = FunctionAgent(
    tools=RytifyToolSpec().to_tool_list(),
    llm=OpenAI(model="gpt-4o-mini"),
    system_prompt=(
        "Answer questions about companies with the rytify tools. Cite the source of every fact. "
        "If rytify says 'ambiguous' or 'not_found', ask the user instead of guessing."
    ),
)

response = await agent.run("What is the LEI of SAP and where is it headquartered?")
print(response)
```

Tools: `get_profile` (by name, LEI or website domain), `search_facts` (question or keywords), `get_fact` (one fact with evidence chain). `RytifyToolSpec(detail="full")` adds verbatim quotes, dates and fact ids.

rytify is also a remote MCP server at `https://rytify.com/mcp` (Streamable HTTP, no key), usable with `llama-index-tools-mcp`. More examples: [rytify-examples](https://github.com/RYTIFY-ai/rytify-examples).

Facts with sources only: no prices, no investment, medical or legal advice. Data terms: [rytify.com/terms](https://rytify.com/terms). Code: MIT.
