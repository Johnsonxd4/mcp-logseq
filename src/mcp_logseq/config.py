from __future__ import annotations

import os
from dataclasses import dataclass


DEFAULT_API_URL = "http://127.0.0.1:12315/api"


@dataclass(frozen=True)
class Settings:
    api_url: str
    token: str
    timeout: float


def load_settings() -> Settings:
    token = os.environ.get("LOGSEQ_API_TOKEN", "").strip()
    if not token:
        raise RuntimeError("LOGSEQ_API_TOKEN is required")

    timeout_raw = os.environ.get("LOGSEQ_TIMEOUT", "15").strip()
    try:
        timeout = float(timeout_raw)
    except ValueError as exc:
        raise RuntimeError("LOGSEQ_TIMEOUT must be a number") from exc

    return Settings(
        api_url=os.environ.get("LOGSEQ_API_URL", DEFAULT_API_URL).strip() or DEFAULT_API_URL,
        token=token,
        timeout=timeout,
    )

