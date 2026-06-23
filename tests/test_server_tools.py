from __future__ import annotations

from typing import Any

import pytest

from mcp_logseq import server


class FakeClient:
    def __init__(self) -> None:
        self.calls: list[tuple[str, list[Any] | None]] = []

    def call(self, method: str, args: list[Any] | None = None) -> dict[str, Any]:
        self.calls.append((method, args))
        return {"method": method, "args": args}


@pytest.fixture
def fake_client(monkeypatch: pytest.MonkeyPatch) -> FakeClient:
    client = FakeClient()
    monkeypatch.setattr(server, "_client", lambda: client)
    return client


def test_logseq_call_passes_arbitrary_method(fake_client: FakeClient) -> None:
    result = server.logseq_call("logseq.Editor.getPage", ["Home"])

    assert result == {"method": "logseq.Editor.getPage", "args": ["Home"]}
    assert fake_client.calls == [("logseq.Editor.getPage", ["Home"])]


@pytest.mark.parametrize(
    ("tool", "args", "expected_method", "expected_args"),
    [
        (server.get_current_page, (), "logseq.Editor.getCurrentPage", None),
        (server.get_page, ("Home",), "logseq.Editor.getPage", ["Home"]),
        (server.get_page_blocks_tree, ("Home",), "logseq.Editor.getPageBlocksTree", ["Home"]),
        (server.get_block, ("uuid-1",), "logseq.Editor.getBlock", ["uuid-1"]),
        (server.search, ("needle",), "logseq.Editor.search", ["needle"]),
    ],
)
def test_read_tools_call_expected_logseq_methods(
    fake_client: FakeClient,
    tool,
    args: tuple[Any, ...],
    expected_method: str,
    expected_args: list[Any] | None,
) -> None:
    result = tool(*args)

    assert result == {"method": expected_method, "args": expected_args}
    assert fake_client.calls == [(expected_method, expected_args)]


def test_query_includes_inputs(fake_client: FakeClient) -> None:
    server.query("[:find ?b :where [?b :block/name ?name]]", ["home"])

    assert fake_client.calls == [
        (
            "logseq.DB.q",
            ["[:find ?b :where [?b :block/name ?name]]", "home"],
        )
    ]


def test_create_page_uses_properties_and_redirect(fake_client: FakeClient) -> None:
    server.create_page("Project", {"type": "work"}, True)

    assert fake_client.calls == [
        ("logseq.Editor.createPage", ["Project", {"type": "work"}, True])
    ]


def test_append_block_in_page_wraps_properties(fake_client: FakeClient) -> None:
    server.append_block_in_page("Project", "TODO ship", {"priority": "A"})

    assert fake_client.calls == [
        (
            "logseq.Editor.appendBlockInPage",
            ["Project", "TODO ship", {"properties": {"priority": "A"}}],
        )
    ]


def test_insert_block_builds_options(fake_client: FakeClient) -> None:
    server.insert_block("uuid-1", "child", sibling=True, before=True, properties={"k": "v"})

    assert fake_client.calls == [
        (
            "logseq.Editor.insertBlock",
            ["uuid-1", "child", {"sibling": True, "before": True, "properties": {"k": "v"}}],
        )
    ]


def test_update_block(fake_client: FakeClient) -> None:
    server.update_block("uuid-1", "new content")

    assert fake_client.calls == [("logseq.Editor.updateBlock", ["uuid-1", "new content"])]


def test_remove_block(fake_client: FakeClient) -> None:
    server.remove_block("uuid-1")

    assert fake_client.calls == [("logseq.Editor.removeBlock", ["uuid-1"])]

