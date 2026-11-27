"""rytify as LangChain tools (REST API). Requires: pip install langchain-core

Data returned by rytify is governed by https://rytify.com/terms.
"""
import json
import urllib.parse
import urllib.request

from langchain_core.tools import tool

BASE_URL = "https://rytify.com"
HEADERS = {"Accept": "application/json", "User-Agent": "rytify-examples/1.0 (+https://github.com/TropicViceMusic/rytify-examples)"}


def _get(path, params):
    url = f"{BASE_URL}{path}?{urllib.parse.urlencode({k: v for k, v in params.items() if v})}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=20) as r:
        return json.load(r)


@tool
def rytify_profile(subject: str = "", lei: str = "", domain: str = "", jurisdiction: str = "") -> str:
    """Verified identity and key facts of a subject (e.g. a company, country or city) from rytify.
    Give a name (subject), a LEI or the domain of the official website. Each fact has a trust level
    (confirmed, likely, disputed, warning, unsourced) and a source. If resolution.status is "ambiguous",
    do not guess: ask the user or call again with lei, domain, jurisdiction or a candidate slug."""
    data = _get("/api/profile", {"subject": subject, "lei": lei, "domain": domain, "jurisdiction": jurisdiction})
    return json.dumps(data, ensure_ascii=False)


@tool
def rytify_ask(question: str) -> str:
    """Search verified facts on rytify by question or keywords, e.g. "capital of Germany".
    Returns facts with trust level, source and a page link to cite."""
    data = _get("/api/ask", {"q": question})
    return json.dumps(data.get("results", [])[:8], ensure_ascii=False)


if __name__ == "__main__":
    profile = json.loads(rytify_profile.invoke({"subject": "SAP"}))
    print(profile["resolution"]["status"], "-", profile["entity"]["name"], "-", profile["meta"]["cite"])
    for f in json.loads(rytify_ask.invoke({"question": "capital of Germany"}))[:3]:
        print(f"[{f['trust']}] {f['statement']}  ({f['source']})")
