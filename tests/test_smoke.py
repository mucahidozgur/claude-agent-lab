"""Live smoke test against the real API; skipped without ANTHROPIC_API_KEY."""

import os

import pytest

from claude_agent_lab import llm


@pytest.mark.skipif(not os.getenv("ANTHROPIC_API_KEY"), reason="no API key")
def test_smoke_reply() -> None:
    """The model must be able to echo SMOKE_OK back."""
    result = llm.ask("Reply with exactly: SMOKE_OK")
    assert "SMOKE_OK" in result
