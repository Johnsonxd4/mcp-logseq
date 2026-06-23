from __future__ import annotations

from mcp_logseq.config import DEFAULT_API_URL
from mcp_logseq.mcp_config import build_mcp_config


def test_build_mcp_config_uses_env_defaults(monkeypatch) -> None:
    monkeypatch.delenv("LOGSEQ_API_TOKEN", raising=False)
    monkeypatch.delenv("LOGSEQ_API_URL", raising=False)

    config = build_mcp_config()
    server = config["mcpServers"]["logseq"]

    assert server["env"]["LOGSEQ_API_TOKEN"] == "your-token"
    assert server["env"]["LOGSEQ_API_URL"] == DEFAULT_API_URL
    assert "command" in server
    assert "args" in server

