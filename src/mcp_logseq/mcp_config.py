from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Any

from .config import DEFAULT_API_URL


def _entrypoint_command() -> tuple[str, list[str]]:
    script = Path(sys.executable).parent / "mcp-logseq"
    if script.exists():
        return str(script), []

    return sys.executable, ["-m", "mcp_logseq.server"]


def build_mcp_config() -> dict[str, Any]:
    command, args = _entrypoint_command()
    return {
        "mcpServers": {
            "logseq": {
                "command": command,
                "args": args,
                "env": {
                    "LOGSEQ_API_TOKEN": os.environ.get("LOGSEQ_API_TOKEN", "your-token"),
                    "LOGSEQ_API_URL": os.environ.get("LOGSEQ_API_URL", DEFAULT_API_URL),
                },
            }
        }
    }

