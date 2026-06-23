from __future__ import annotations

import httpx
import pytest
import respx

from mcp_logseq.client import LogseqApiError, LogseqClient


def test_call_rejects_empty_method() -> None:
    client = LogseqClient("http://127.0.0.1:12315/api", "secret")

    with pytest.raises(ValueError, match="method"):
        client.call(" ")


@respx.mock
def test_call_posts_logseq_payload() -> None:
    route = respx.post("http://127.0.0.1:12315/api").mock(
        return_value=httpx.Response(200, json={"name": "Journal"})
    )
    client = LogseqClient("http://127.0.0.1:12315/api", "secret")

    result = client.call("logseq.Editor.getPage", ["Journal"])

    assert result == {"name": "Journal"}
    request = route.calls.last.request
    assert request.headers["Authorization"] == "Bearer secret"
    assert request.read() == b'{"method":"logseq.Editor.getPage","args":["Journal"]}'


@respx.mock
def test_call_raises_for_http_error() -> None:
    respx.post("http://127.0.0.1:12315/api").mock(
        return_value=httpx.Response(401, text="unauthorized")
    )
    client = LogseqClient("http://127.0.0.1:12315/api", "bad-token")

    with pytest.raises(LogseqApiError, match="HTTP 401"):
        client.call("logseq.Editor.getCurrentPage")


@respx.mock
def test_call_raises_for_logseq_error_payload() -> None:
    respx.post("http://127.0.0.1:12315/api").mock(
        return_value=httpx.Response(200, json={"error": "unknown method"})
    )
    client = LogseqClient("http://127.0.0.1:12315/api", "secret")

    with pytest.raises(LogseqApiError, match="unknown method"):
        client.call("logseq.Unknown.method")


@respx.mock
def test_call_raises_for_non_json_response() -> None:
    respx.post("http://127.0.0.1:12315/api").mock(
        return_value=httpx.Response(200, text="not json")
    )
    client = LogseqClient("http://127.0.0.1:12315/api", "secret")

    with pytest.raises(LogseqApiError, match="non-JSON"):
        client.call("logseq.Editor.getCurrentPage")


@respx.mock
def test_call_raises_for_connection_error() -> None:
    respx.post("http://127.0.0.1:12315/api").mock(
        side_effect=httpx.ConnectError("connection refused")
    )
    client = LogseqClient("http://127.0.0.1:12315/api", "secret")

    with pytest.raises(LogseqApiError, match="Could not reach"):
        client.call("logseq.Editor.getCurrentPage")
