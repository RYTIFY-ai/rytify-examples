"""rytify tool spec: verified facts with sources for LlamaIndex agents."""

from __future__ import annotations

from typing import Any, Dict, Optional

from llama_index.core.tools.tool_spec.base import BaseToolSpec

from llama_index.tools.rytify._client import RytifyAPIError, get_json

__version__ = "0.1.0"


class RytifyToolSpec(BaseToolSpec):
    """Tools for rytify (https://rytify.com), the verified memory for AI.

    Every fact carries a trust level ("confirmed", "likely", "disputed"), a source link and a date.
    If a name is ambiguous or rytify has no verified data, the answer says so ("ambiguous",
    "not_found") with a ready-made question for the user instead of a guess. No API key needed.
    """

    spec_functions = ["get_profile", "search_facts", "get_fact"]

    def __init__(self, base_url: Optional[str] = None, detail: str = "short", timeout: float = 20.0) -> None:
        self.base_url = base_url
        self.detail = detail
        self.timeout = timeout

    def _get(self, path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        try:
            return get_json(path, params, base_url=self.base_url, timeout=self.timeout, version=__version__)
        except RytifyAPIError as e:
            return {"error": str(e)}

    def get_profile(self, subject: Optional[str] = None, lei: Optional[str] = None, domain: Optional[str] = None,
                    jurisdiction: Optional[str] = None) -> Dict[str, Any]:
        """Verified identity and key facts of a subject, e.g. a company: legal name, legal form, LEI and LEI status,
        headquarters, CEO, official website, founding year, industry, parent.

        Give at least one of subject (name), lei or domain. Cite the source of each fact. If
        resolution.status is "ambiguous" or "not_found", do not guess: ask the user the "ask_user" question
        or call again with lei, domain or jurisdiction.

        Args:
            subject: Name, slug or symbol, e.g. "SAP" or "Siemens".
            lei: Legal Entity Identifier (20 characters).
            domain: Domain of the official website, e.g. "siemens.com".
            jurisdiction: Optional country name or ISO code to narrow same-name results, e.g. "DE".
        """
        if not (subject or lei or domain):
            return {"error": "Give at least one of subject, lei or domain."}
        return self._get("/api/profile", {"subject": subject, "lei": lei, "domain": domain,
                                          "jurisdiction": jurisdiction, "detail": self.detail})

    def search_facts(self, query: str) -> Dict[str, Any]:
        """Search verified facts by question or keywords, e.g. "SAP headquarters" or "capital of Germany".
        Returns matching facts with trust level, source and page link.

        Args:
            query: Question or keywords (2-200 characters).
        """
        return self._get("/api/ask", {"q": query})

    def get_fact(self, fact_id: str) -> Dict[str, Any]:
        """One fact by its id (from get_profile or search_facts) with its evidence chain, versions and review history.

        Args:
            fact_id: Fact id (UUID).
        """
        return self._get(f"/api/atom/{fact_id.strip()}")
