"""Call a rytify MCP tool over plain HTTP (JSON-RPC), without an MCP SDK.

Usage:
    python mcp_call.py get_profile '{"subject":"Siemens"}'
    python mcp_call.py ask '{"query":"capital of France","limit":3}'

Data returned by rytify is governed by https://rytify.com/terms.
"""
import json
import os
import sys
import urllib.request

MCP_URL = os.environ.get("RYTIFY_MCP_URL", "https://rytify.com/mcp")
HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "rytify-examples/1.0 (+https://github.com/TropicViceMusic/rytify-examples)",
}


def rpc(method, params=None, id_=1):
    body = {"jsonrpc": "2.0", "id": id_, "method": method}
    if params is not None:
        body["params"] = params
    req = urllib.request.Request(MCP_URL, data=json.dumps(body).encode(), headers=HEADERS, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        text = resp.read().decode()
    # Some servers answer as an event stream ("data: {...}"); rytify answers with JSON.
    if text.startswith("event:") or text.startswith("data:"):
        text = next(l[5:].strip() for l in text.splitlines() if l.startswith("data:"))
    msg = json.loads(text)
    if "error" in msg:
        raise RuntimeError(msg["error"])
    return msg["result"]


def call_tool(name, arguments):
    result = rpc("tools/call", {"name": name, "arguments": arguments}, id_=2)
    text = result["content"][0]["text"]
    if result.get("isError"):
        raise RuntimeError(text)
    return json.loads(text)


if __name__ == "__main__":
    rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "rytify-examples", "version": "1.0"}})
    name = sys.argv[1] if len(sys.argv) > 1 else "get_profile"
    args = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {"subject": "Siemens"}
    print(json.dumps(call_tool(name, args), indent=2, ensure_ascii=False))
