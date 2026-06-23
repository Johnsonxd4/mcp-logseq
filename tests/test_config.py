from __future__ import annotations

import pytest

from mcp_logseq.config import DEFAULT_API_URL, load_settings


def test_load_settings_requires_token(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("LOGSEQ_API_TOKEN", raising=False)

    with pytest.raises(RuntimeError, match="LOGSEQ_API_TOKEN"):
        load_settings()


def test_load_settings_uses_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LOGSEQ_API_TOKEN", "secret")
    monkeypatch.delenv("LOGSEQ_API_URL", raising=False)
    monkeypatch.delenv("LOGSEQ_TIMEOUT", raising=False)

    settings = load_settings()

    assert settings.api_url == DEFAULT_API_URL
    assert settings.token == "secret"
    assert settings.timeout == 15

