import os

import pytest

from llama_index.core.tools.tool_spec.base import BaseToolSpec
from llama_index.tools.rytify import RytifyToolSpec


def test_class():
    assert BaseToolSpec.__name__ in [b.__name__ for b in RytifyToolSpec.__mro__]


def test_tool_list():
    names = [t.metadata.name for t in RytifyToolSpec().to_tool_list()]
    assert names == ["get_profile", "search_facts", "get_fact"]


def test_profile_needs_identifier():
    assert "error" in RytifyToolSpec().get_profile()


@pytest.mark.skipif(not os.environ.get("RYTIFY_BASE_URL") and not os.environ.get("RYTIFY_LIVE"), reason="network test")
def test_profile_live():
    data = RytifyToolSpec().get_profile(subject="SAP")
    assert data["resolution"]["status"] == "exact"
    amb = RytifyToolSpec().get_profile(subject="Continental")
    assert amb["resolution"]["status"] == "ambiguous"
