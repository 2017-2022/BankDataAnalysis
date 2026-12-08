"""Smoke test for Streamlit application entry point."""

from pathlib import Path

from streamlit.testing.v1 import AppTest

APP_PATH = Path(__file__).resolve().parent.parent / "app.py"


def test_app_renders_tabs_without_error() -> None:
    at = AppTest.from_file(str(APP_PATH)).run()

    assert not at.exception
    assert len(at.title) == 1
    assert "银行营销数据分析与认购预测系统" in at.title[0].value
    assert len(at.tabs) == 2
