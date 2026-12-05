import json
from typing import Type
from unittest.mock import patch

import pytest
from langchain_tests.unit_tests import ToolsUnitTests

from langchain_rytify import RytifyFactTool, RytifyProfileTool, RytifySearchTool, get_rytify_tools


class TestRytifyProfileToolStandard(ToolsUnitTests):
    @property
    def tool_constructor(self) -> Type[RytifyProfileTool]:
        return RytifyProfileTool

    @property
    def tool_constructor_params(self) -> dict:
        return {}

    @property
    def tool_invoke_params_example(self) -> dict:
        return {"subject": "SAP"}


class TestRytifySearchToolStandard(ToolsUnitTests):
    @property
    def tool_constructor(self) -> Type[RytifySearchTool]:
        return RytifySearchTool

    @property
    def tool_constructor_params(self) -> dict:
        return {}

    @property
    def tool_invoke_params_example(self) -> dict:
        return {"query": "SAP headquarters"}


def test_profile_sends_only_given_params():
    with patch("langchain_rytify.tools.get_json", return_value={"resolution": {"status": "exact"}}) as m:
        out = RytifyProfileTool(detail="full").invoke({"subject": "Siemens", "jurisdiction": "DE"})
    path, params = m.call_args.args
    assert path == "/api/profile"
    assert params["subject"] == "Siemens" and params["jurisdiction"] == "DE" and params["detail"] == "full"
    assert json.loads(out)["resolution"]["status"] == "exact"


def test_profile_requires_identifier():
    with pytest.raises(Exception):
        RytifyProfileTool().invoke({"jurisdiction": "DE"})


def test_fact_path():
    with patch("langchain_rytify.tools.get_json", return_value={"id": "x"}) as m:
        RytifyFactTool().invoke({"fact_id": " 9a0619a2-3588-4ee7-8ac7-a5adb3330026 "})
    assert m.call_args.args[0] == "/api/atom/9a0619a2-3588-4ee7-8ac7-a5adb3330026"


def test_toolkit_names():
    assert [t.name for t in get_rytify_tools()] == ["rytify_get_profile", "rytify_search", "rytify_get_fact"]
