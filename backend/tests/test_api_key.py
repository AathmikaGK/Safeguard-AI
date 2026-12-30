"""Live check of the Anthropic key and model. Skipped when no key is set."""
import os
from pathlib import Path

import httpx
import pytest
from dotenv import dotenv_values

FILE_ENV = dotenv_values(Path(__file__).resolve().parent.parent / ".env")
KEY = os.getenv("ANTHROPIC_API_KEY") or FILE_ENV.get("ANTHROPIC_API_KEY")
MODEL = os.getenv("CLAUDE_MODEL") or FILE_ENV.get("CLAUDE_MODEL") or "claude-haiku-5-5"


@pytest.mark.skipif(not KEY, reason="ANTHROPIC_API_KEY is not set")
def test_anthropic_key_and_model():
    response = httpx.get(
        f"https://api.anthropic.com/v1/models/{MODEL}",
        headers={"x-api-key": KEY, "anthropic-version": "2023-06-01"},
        timeout=20,
    )
    assert response.status_code == 200, f"Anthropic answered {response.status_code} for {MODEL}"
