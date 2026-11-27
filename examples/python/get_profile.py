"""Look up a verified profile on rytify (https://rytify.com).

Usage:
    python get_profile.py SAP
    python get_profile.py --lei 529900D6BF99LW9R2E68
    python get_profile.py --domain siemens.com
    python get_profile.py Volvo      # ambiguous: lists candidates
    python get_profile.py ab-volvo   # one candidate by its slug

Data returned by rytify is governed by https://rytify.com/terms (not by this
repository's MIT licence). Cite "rytify" and the page given in the answer.
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

BASE_URL = os.environ.get("RYTIFY_BASE_URL", "https://rytify.com")
USER_AGENT = "rytify-examples/1.0 (+https://github.com/TropicViceMusic/rytify-examples)"


def get_profile(subject=None, lei=None, domain=None, jurisdiction=None):
    params = {k: v for k, v in {"subject": subject, "lei": lei, "domain": domain, "jurisdiction": jurisdiction}.items() if v}
    if not params:
        raise ValueError("Give a subject, lei or domain.")
    url = f"{BASE_URL}/api/profile?{urllib.parse.urlencode(params)}"
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    key = os.environ.get("RYTIFY_KEY")  # optional free key, raises the daily limit
    if key:
        headers["x-rytify-key"] = key
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20) as resp:
        return json.load(resp)


def main():
    p = argparse.ArgumentParser(description="Verified profile from rytify")
    p.add_argument("subject", nargs="?", help="Name, slug or symbol, e.g. SAP")
    p.add_argument("--lei")
    p.add_argument("--domain")
    p.add_argument("--jurisdiction", help="Country name or ISO code, e.g. DE")
    a = p.parse_args()

    data = get_profile(a.subject, a.lei, a.domain, a.jurisdiction)
    res = data.get("resolution", {})
    status = res.get("status")

    if status == "ambiguous":
        # Never guess: show the candidates and let the user (or your agent) pick one.
        print("Several subjects match. Pick one and call again with its slug, lei or domain:")
        for c in res.get("candidates", []):
            extra = ", ".join(x for x in (c.get("headquarters"), c.get("lei") and f"LEI {c['lei']}") if x)
            print(f"  - {c['name']} (slug: {c['slug']})" + (f" [{extra}]" if extra else ""))
        return 2
    if status != "exact":
        print(data.get("hint", "Not found."))
        for c in res.get("candidates", []):
            print(f"  - {c['name']} (slug: {c['slug']})")
        return 1

    ent = data["entity"]
    print(f"{ent['name']} ({ent.get('kind')}) - {ent['page']}")
    if res.get("matched_by") == "partial_name":
        print("Note: matched by part of the name. Check that this is the subject you meant.")
    print()
    for field, f in data.get("facts", {}).items():
        # "statement" is the verified sentence; "value" is a short form where one exists.
        src = (f.get("source") or {}).get("url", "")
        print(f"{field:18} {f['trust']:10} {f.get('statement')}")
        print(f"{'':18} source: {src}")
    for alert in data.get("alerts", []):
        print(f"\nALERT {alert.get('type')} ({alert.get('field')}): {alert.get('note')}")
    print(f"\n{data['meta']['cite']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
