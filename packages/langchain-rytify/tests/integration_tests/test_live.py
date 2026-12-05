"""Calls the live rytify API (or RYTIFY_BASE_URL). Run with: pytest -m integration"""
import json

import pytest

from langchain_rytify import RytifyProfileTool, RytifySearchTool

pytestmark = pytest.mark.integration


def test_profile_exact():
    data = json.loads(RytifyProfileTool().invoke({"subject": "SAP"}))
    assert data["resolution"]["status"] == "exact"
    assert data["entity"]["name"] == "SAP"


def test_profile_ambiguous_does_not_guess():
    data = json.loads(RytifyProfileTool().invoke({"subject": "Continental"}))
    assert data["resolution"]["status"] == "ambiguous"
    assert data["resolution"]["candidates"]


def test_search():
    data = json.loads(RytifySearchTool().invoke({"query": "SAP headquarters"}))
    assert "results" in data or "facts" in data
