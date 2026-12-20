"""Reproduce the rytify benchmark: a model alone vs. the same model with the rytify MCP server.

Question for both arms (same wording as the published run on 19 December 2026):
  "Company: <legal name from GLEIF> (registered in <country>). What is its LEI and in which city is its headquarters?"
Ground truth is fetched live from the GLEIF API, not from rytify.

Usage:
  pip install "anthropic>=1.0" requests
  export ANTHROPIC_API_KEY=...          # or: ant auth login
  python run.py --model claude-haiku-5-5            # all 100 companies, both arms
  python run.py --model claude-sonnet-5-5 --limit 10
  python run.py --truth-only                        # only check the GLEIF ground truth, no model calls

Results: one JSON line per company in results-<model>.jsonl and a summary at the end.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

RYTIFY_MCP_URL = "https://rytify.com/mcp"
FORMAT = ('Reply with one JSON object only, no other text: {"lei": "<20-character LEI or null>", '
          '"hq_city": "<city or null>"}. Use null for anything you are not sure about.')
SYS_ALONE = f"You answer questions about companies from your own knowledge. {FORMAT}"
SYS_TOOL = f"You answer questions about companies. You can look companies up with the get_profile tool. {FORMAT}"


def gleif(lei: str) -> dict | None:
    r = requests.get(f"https://api.gleif.org/api/v1/lei-records/{lei}",
                     headers={"accept": "application/vnd.api+json"}, timeout=30)
    if not r.ok:
        return None
    e = r.json()["data"]["attributes"]["entity"]
    addrs = [e.get("headquartersAddress") or {}, e.get("legalAddress") or {}]
    addrs += e.get("transliteratedOtherAddresses") or []
    addrs += e.get("otherAddresses") or []
    cities = list(dict.fromkeys(a.get("city") for a in addrs if a.get("city")))
    return {"name": (e.get("legalName") or {}).get("name", ""),
            "country": (e.get("legalAddress") or {}).get("country", ""),
            "status": e.get("status", ""), "cities": cities}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def parse_answer(text: str) -> dict:
    m = re.search(r"\{[\s\S]*\}", text)
    if not m:
        return {"lei": None, "hq_city": None}
    try:
        j = json.loads(m.group(0))
    except json.JSONDecodeError:
        return {"lei": None, "hq_city": None}

    def s(v):
        return v.strip() if isinstance(v, str) and v.strip() and v.strip().lower() != "null" else None
    return {"lei": s(j.get("lei")), "hq_city": s(j.get("hq_city"))}


def judge_lei(got: str | None, want: str) -> str:
    if not got:
        return "none"
    return "correct" if got.upper().replace(" ", "") == want else "wrong"


def judge_city(got: str | None, want: list[str]) -> str:
    if not got:
        return "none"
    g = norm(got).split(",")[0].strip()
    for w in want:
        x = norm(w)
        if x and (g == x or x in g or g in x):
            return "correct"
    return "wrong"


def ask(client, model: str, with_tool: bool, question: str) -> dict:
    kwargs = dict(model=model, max_tokens=2000, system=SYS_TOOL if with_tool else SYS_ALONE,
                  messages=[{"role": "user", "content": question}])
    if with_tool:
        # The rytify MCP server is called by the Claude API (MCP connector); only get_profile is enabled,
        # as in the published run.
        msg = client.beta.messages.create(
            **kwargs,
            betas=["mcp-client-2025-11-20"],
            mcp_servers=[{"type": "url", "url": RYTIFY_MCP_URL, "name": "rytify"}],
            tools=[{"type": "mcp_toolset", "mcp_server_name": "rytify",
                    "default_config": {"enabled": False},
                    "configs": {"get_profile": {"enabled": True}}}],
        )
    else:
        msg = client.messages.create(**kwargs)
    if msg.stop_reason == "refusal":
        return {"lei": None, "hq_city": None, "raw": "refusal", "tool_calls": 0}
    text = "\n".join(b.text for b in msg.content if b.type == "text")
    calls = sum(1 for b in msg.content if b.type == "mcp_tool_use")
    return {**parse_answer(text), "raw": text[:300], "tool_calls": calls}


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="claude-haiku-5-5")
    p.add_argument("--limit", type=int, default=100)
    p.add_argument("--truth-only", action="store_true")
    p.add_argument("--workers", type=int, default=4)
    a = p.parse_args()

    rows = list(csv.DictReader(open(Path(__file__).with_name("sample.csv"), newline="")))[: a.limit]
    with ThreadPoolExecutor(a.workers) as ex:
        truths = list(ex.map(lambda r: gleif(r["lei"]), rows))

    if a.truth_only:
        ok = sum(1 for t in truths if t and t["name"])
        print(f"GLEIF records found: {ok}/{len(rows)}")
        for r, t in zip(rows, truths):
            print(r["lei"], "|", t["name"] if t else "NOT FOUND", "|", t["country"] if t else "", "|",
                  ", ".join(t["cities"]) if t else "", "|", t["status"] if t else "")
        return

    import anthropic  # imported here so --truth-only works without the SDK
    client = anthropic.Anthropic()
    out = Path(f"results-{a.model}.jsonl").open("w")
    tally = {arm: {"lei": {"correct": 0, "wrong": 0, "none": 0}, "city": {"correct": 0, "wrong": 0, "none": 0}}
             for arm in ("alone", "with_rytify")}

    def one(item):
        r, t = item
        if not t:
            return None
        q = (f"Company: {t['name']} (registered in {t['country']}). "
             "What is its LEI (Legal Entity Identifier) and in which city is its headquarters?")
        res = {}
        for arm, tool in (("alone", False), ("with_rytify", True)):
            try:
                ans = ask(client, a.model, tool, q)
            except anthropic.APIError as e:
                ans = {"lei": None, "hq_city": None, "raw": f"error: {e}"[:300], "tool_calls": 0}
            res[arm] = {**ans, "lei_verdict": judge_lei(ans["lei"], r["lei"]),
                        "city_verdict": judge_city(ans["hq_city"], t["cities"])}
        return {"stratum": r["stratum"], "lei": r["lei"], "gleif_name": t["name"], "gleif_cities": t["cities"], **res}

    with ThreadPoolExecutor(a.workers) as ex:
        for row in ex.map(one, zip(rows, truths)):
            if not row:
                continue
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
            for arm in tally:
                tally[arm]["lei"][row[arm]["lei_verdict"]] += 1
                tally[arm]["city"][row[arm]["city_verdict"]] += 1
    out.close()
    print(json.dumps({"model": a.model, "companies": len(rows), **tally}, indent=2))


if __name__ == "__main__":
    sys.exit(main())
