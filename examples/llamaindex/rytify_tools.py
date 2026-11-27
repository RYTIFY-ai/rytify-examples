"""rytify as LlamaIndex tools (REST API). Requires: pip install llama-index-core

Data returned by rytify is governed by https://rytify.com/terms.
"""
import json
import urllib.parse
import urllib.request

from llama_index.core.tools import FunctionTool

BASE_URL = "https://rytify.com"
HEADERS = {"Accept": "application/json", "User-Agent": "rytify-examples/1.0 (+https://github.com/TropicViceMusic/rytify-examples)"}


def _get(path, params):
    url = f"{BASE_URL}{path}?{urllib.parse.urlencode({k: v for k, v in params.items() if v})}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=20) as r:
        return json.load(r)


def rytify_profile(subject: str = "", lei: str = "", domain: str = "", jurisdiction: str = "") -> dict:
    """Verified identity and key facts of a subject (company, country, city ...) from rytify.
    Give a name (subject), a LEI or a domain. If resolution.status is "ambiguous", do not guess:
    ask the user or call again with lei, domain, jurisdiction or a candidate slug.
    Cite the source of each fact and the page in meta.cite."""
    return _get("/api/profile", {"subject": subject, "lei": lei, "domain": domain, "jurisdiction": jurisdiction})


def rytify_ask(question: str) -> list:
    """Search verified facts on rytify by question or keywords. Each fact has a trust level and a source."""
    return _get("/api/ask", {"q": question}).get("results", [])[:8]


TOOLS = [FunctionTool.from_defaults(fn=rytify_profile), FunctionTool.from_defaults(fn=rytify_ask)]

if __name__ == "__main__":
    for t in TOOLS:
        print(t.metadata.name, "-", t.metadata.description.splitlines()[0][:90])
    out = TOOLS[0].call(domain="sap.com")
    print(out.raw_output["resolution"]["status"], out.raw_output.get("entity", {}).get("name"))
