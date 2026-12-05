"""LangChain tools for rytify, the verified memory for AI.

Every fact rytify returns carries a trust level, a source link and a date. When rytify has no
verified data or a name is ambiguous, it says so instead of guessing.
"""

from __future__ import annotations

import asyncio
import json
from typing import Any, Literal, Optional, Type

from langchain_core.callbacks import AsyncCallbackManagerForToolRun, CallbackManagerForToolRun
from langchain_core.tools import BaseTool, ToolException
from pydantic import BaseModel, Field, model_validator

from langchain_rytify._client import RytifyAPIError, get_json
from langchain_rytify._version import __version__

_GUIDANCE = (
    "Cite the source of each fact. Treat trust 'confirmed' as fact, say so when a value is only "
    "'likely', and never state 'disputed' values as fact. If resolution.status is 'ambiguous' or "
    "'not_found', do not guess: ask the user (the answer contains a ready-made 'ask_user' question) "
    "or call again with lei, domain or jurisdiction."
)


class RytifyProfileInput(BaseModel):
    """Input for the rytify profile tool."""

    subject: Optional[str] = Field(default=None, description='Name, slug or symbol, e.g. "SAP", "Siemens" or "France".')
    lei: Optional[str] = Field(default=None, description="Legal Entity Identifier (20 characters).")
    domain: Optional[str] = Field(default=None, description='Domain of the official website, e.g. "siemens.com".')
    jurisdiction: Optional[str] = Field(default=None, description='Optional country name or ISO code to narrow same-name results, e.g. "DE".')

    @model_validator(mode="after")
    def _one_identifier(self) -> "RytifyProfileInput":
        if not (self.subject or self.lei or self.domain):
            raise ValueError("Give at least one of subject, lei or domain.")
        return self


class RytifyAskInput(BaseModel):
    """Input for the rytify search tool."""

    query: str = Field(description='Question or keywords, e.g. "SAP headquarters" or "capital of Germany" (2-200 characters).')


class RytifyFactInput(BaseModel):
    """Input for the rytify fact tool."""

    fact_id: str = Field(description="Fact id (UUID) from rytify_get_profile or rytify_search.")


class _RytifyBaseTool(BaseTool):
    base_url: Optional[str] = None
    """API base URL. Defaults to https://rytify.com (or the RYTIFY_BASE_URL environment variable)."""
    timeout: float = 20.0
    handle_tool_error: bool = True

    def _get(self, path: str, params: Optional[dict] = None) -> str:
        try:
            data = get_json(path, params, base_url=self.base_url, timeout=self.timeout, version=__version__)
        except RytifyAPIError as e:
            raise ToolException(str(e)) from e
        return json.dumps(data, ensure_ascii=False)


class RytifyProfileTool(_RytifyBaseTool):
    """Look up the identity and key facts of a company (or country, city, reference code) on rytify.

    Setup:
        .. code-block:: bash

            pip install -U langchain-rytify

        No API key is needed.

    Instantiate:
        .. code-block:: python

            from langchain_rytify import RytifyProfileTool

            tool = RytifyProfileTool()  # detail="full" adds quotes, dates and fact ids

    Invoke directly with args:
        .. code-block:: python

            tool.invoke({"subject": "SAP"})

        .. code-block:: python

            '{"resolution": {"status": "exact", ...}, "answer": "SAP (company) - legal name: SAP SE [GLEIF]; ...", ...}'
    """

    name: str = "rytify_get_profile"
    description: str = (
        "Verified identity and key facts of a subject in one call, e.g. a company: legal name, legal form, "
        "LEI and LEI status, headquarters, CEO, chair, official website, founding year, industry, parent. "
        "Give subject (name), lei or domain; jurisdiction narrows same-name results. " + _GUIDANCE
    )
    args_schema: Type[BaseModel] = RytifyProfileInput
    detail: Literal["short", "full"] = "short"
    """"short" (few tokens) or "full" (adds per-field statements, verbatim quotes, dates and fact ids)."""

    def _run(self, subject: Optional[str] = None, lei: Optional[str] = None, domain: Optional[str] = None,
             jurisdiction: Optional[str] = None, run_manager: Optional[CallbackManagerForToolRun] = None) -> str:
        return self._get("/api/profile", {"subject": subject, "lei": lei, "domain": domain,
                                          "jurisdiction": jurisdiction, "detail": self.detail})

    async def _arun(self, subject: Optional[str] = None, lei: Optional[str] = None, domain: Optional[str] = None,
                    jurisdiction: Optional[str] = None, run_manager: Optional[AsyncCallbackManagerForToolRun] = None) -> str:
        return await asyncio.to_thread(self._run, subject, lei, domain, jurisdiction)


class RytifySearchTool(_RytifyBaseTool):
    """Search verified facts on rytify by question or keywords.

    Setup:
        .. code-block:: bash

            pip install -U langchain-rytify

    Instantiate:
        .. code-block:: python

            from langchain_rytify import RytifySearchTool

            tool = RytifySearchTool()

    Invoke directly with args:
        .. code-block:: python

            tool.invoke({"query": "SAP headquarters"})
    """

    name: str = "rytify_search"
    description: str = (
        "Search verified facts by question or keywords, e.g. 'SAP headquarters' or 'capital of Germany'. "
        "Returns matching facts with trust level, source and page link. " + _GUIDANCE
    )
    args_schema: Type[BaseModel] = RytifyAskInput

    def _run(self, query: str, run_manager: Optional[CallbackManagerForToolRun] = None) -> str:
        return self._get("/api/ask", {"q": query})

    async def _arun(self, query: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None) -> str:
        return await asyncio.to_thread(self._run, query)


class RytifyFactTool(_RytifyBaseTool):
    """Get one rytify fact with its full evidence chain, versions and review history.

    Instantiate:
        .. code-block:: python

            from langchain_rytify import RytifyFactTool

            tool = RytifyFactTool()

    Invoke directly with args:
        .. code-block:: python

            tool.invoke({"fact_id": "9a0619a2-3588-4ee7-8ac7-a5adb3330026"})
    """

    name: str = "rytify_get_fact"
    description: str = (
        "One fact by its id (from rytify_get_profile or rytify_search) with its evidence chain: source, "
        "verbatim quote, independent paths, reviewers, date, all versions and the review history."
    )
    args_schema: Type[BaseModel] = RytifyFactInput

    def _run(self, fact_id: str, run_manager: Optional[CallbackManagerForToolRun] = None) -> str:
        return self._get(f"/api/atom/{fact_id.strip()}")

    async def _arun(self, fact_id: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None) -> str:
        return await asyncio.to_thread(self._run, fact_id)


def get_rytify_tools(**kwargs: Any) -> list[BaseTool]:
    """All read-only rytify tools with shared settings (e.g. ``base_url``, ``timeout``)."""
    detail = kwargs.pop("detail", "short")
    return [RytifyProfileTool(detail=detail, **kwargs), RytifySearchTool(**kwargs), RytifyFactTool(**kwargs)]
