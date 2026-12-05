"""Small HTTP client for the public rytify API (no key needed, standard library only)."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = "https://rytify.com"
USER_AGENT = "llama-index-tools-rytify/{version} (+https://github.com/RYTIFY-ai/rytify-examples)"


class RytifyAPIError(RuntimeError):
    """Raised when the rytify API cannot be reached or answers with an error."""


def _base_url(base_url: Optional[str]) -> str:
    return (base_url or os.environ.get("RYTIFY_BASE_URL") or DEFAULT_BASE_URL).rstrip("/")


def get_json(path: str, params: Optional[Dict[str, Any]] = None, *, base_url: Optional[str] = None,
             timeout: float = 20.0, version: str = "0") -> Dict[str, Any]:
    """GET a rytify API path and return the decoded JSON body.

    Empty parameters are dropped. HTTP 400 answers carry a helpful message and are returned
    as a dict with an ``error`` key instead of raising, so an agent can correct its call.
    """
    query = {k: str(v).strip() for k, v in (params or {}).items() if v is not None and str(v).strip()}
    url = f"{_base_url(base_url)}{path}"
    if query:
        url += "?" + urllib.parse.urlencode(query)
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": USER_AGENT.format(version=version)})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        try:
            data = json.loads(body)
        except ValueError:
            data = {"error": body[:300] or e.reason}
        if e.code in (400, 404, 429):
            data.setdefault("error", e.reason)
            data["http_status"] = e.code
            return data
        raise RytifyAPIError(f"rytify API error {e.code}: {data.get('error', e.reason)}") from e
    except (urllib.error.URLError, TimeoutError) as e:
        raise RytifyAPIError(f"rytify API not reachable: {e}") from e
