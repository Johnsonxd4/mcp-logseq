from __future__ import annotations

import json

from mcp_logseq import server


def test_main_print_config_outputs_json(capsys) -> None:
    server.main(["--print-config"])

    output = capsys.readouterr().out
    config = json.loads(output)

    assert config["mcpServers"]["logseq"]["env"]["LOGSEQ_API_URL"] == "http://127.0.0.1:12315/api"
    assert config["mcpServers"]["logseq"]["command"]


def test_main_starts_stdio_transport(monkeypatch) -> None:
    calls = []

    monkeypatch.setenv("LOGSEQ_API_TOKEN", "secret")
    monkeypatch.setattr(server.mcp, "run", lambda **kwargs: calls.append(kwargs))

    server.main([])

    assert calls == [{"transport": "stdio"}]
