"""Ask rytify a question and print the best matching facts.

Usage: python ask.py "capital of Germany"

Data returned by rytify is governed by https://rytify.com/terms.
"""
import json
import os
import sys
import urllib.parse
import urllib.request

BASE_URL = os.environ.get("RYTIFY_BASE_URL", "https://rytify.com")
USER_AGENT = "rytify-examples/1.0 (+https://github.com/TropicViceMusic/rytify-examples)"


def ask(question):
    url = f"{BASE_URL}/api/ask?{urllib.parse.urlencode({'q': question})}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) or "capital of Germany"
    data = ask(q)
    results = data.get("results", [])
    if not results:
        print("No facts found.")
    for r in results:
        print(f"[{r['trust']}] {r['statement']}")
        print(f"    source: {r['source']}  |  page: {r['page']}")
