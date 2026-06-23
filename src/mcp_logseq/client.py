from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import httpx


class LogseqApiError(RuntimeError):
    """Raised when Logseq returns an error response."""


@dataclass(frozen=True)
class LogseqClient:
    api_url: str
    token: str
    timeout: float = 15.0

    def call(self, method: str, args: list[Any] | None = None) -> Any:
        if not method or not method.strip():
            raise ValueError("method must not be empty")

        payload = {"method": method, "args": args or []}
        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }

        try:
            response = httpx.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=self.timeout,
            )
            response.raise_for_status()
        except httpx.HTTPStatusError as exc:
            raise LogseqApiError(
                f"Logseq API returned HTTP {exc.response.status_code}: {exc.response.text}"
            ) from exc
        except httpx.HTTPError as exc:
            raise LogseqApiError(f"Could not reach Logseq API: {exc}") from exc

        try:
            data = response.json()
        except ValueError as exc:
            raise LogseqApiError(f"Logseq API returned non-JSON response: {response.text}") from exc

        if isinstance(data, dict) and "error" in data:
            raise LogseqApiError(f"Logseq API error: {data['error']}")

        return data

