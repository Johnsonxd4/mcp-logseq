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
        (server.get_current_graph, (), "logseq.App.getCurrentGraph", None),
        (server.get_current_graph_configs, (), "logseq.App.getCurrentGraphConfigs", []),
        (
            server.get_current_graph_configs,
            (["preferredFormat"],),
            "logseq.App.getCurrentGraphConfigs",
            ["preferredFormat"],
        ),
        (server.get_current_graph_favorites, (), "logseq.App.getCurrentGraphFavorites", None),
        (server.get_current_graph_recent, (), "logseq.App.getCurrentGraphRecent", None),
        (server.get_current_graph_templates, (), "logseq.App.getCurrentGraphTemplates", None),
        (server.get_user_configs, (), "logseq.App.getUserConfigs", None),
        (server.get_app_info, (), "logseq.App.getInfo", []),
        (server.get_app_info, ("version",), "logseq.App.getInfo", ["version"]),
        (server.check_current_is_db_graph, (), "logseq.App.checkCurrentIsDbGraph", None),
        (server.get_current_page, (), "logseq.Editor.getCurrentPage", None),
        (server.get_current_block, (), "logseq.Editor.getCurrentBlock", None),
        (server.get_current_page_blocks_tree, (), "logseq.Editor.getCurrentPageBlocksTree", None),
        (server.get_all_pages, (), "logseq.Editor.getAllPages", []),
        (server.get_all_pages, ("repo",), "logseq.Editor.getAllPages", ["repo"]),
        (server.get_all_tags, (), "logseq.Editor.getAllTags", None),
        (server.get_all_properties, (), "logseq.Editor.getAllProperties", None),
        (server.get_page, ("Home",), "logseq.Editor.getPage", ["Home"]),
        (server.get_page, ("Home", True), "logseq.Editor.getPage", ["Home", {"includeChildren": True}]),
        (server.get_page_blocks_tree, ("Home",), "logseq.Editor.getPageBlocksTree", ["Home"]),
        (
            server.get_page_linked_references,
            ("Home",),
            "logseq.Editor.getPageLinkedReferences",
            ["Home"],
        ),
        (server.get_page_properties, ("Home",), "logseq.Editor.getPageProperties", ["Home"]),
        (
            server.get_pages_from_namespace,
            ("area",),
            "logseq.Editor.getPagesFromNamespace",
            ["area"],
        ),
        (
            server.get_pages_tree_from_namespace,
            ("area",),
            "logseq.Editor.getPagesTreeFromNamespace",
            ["area"],
        ),
        (server.get_block, ("uuid-1",), "logseq.Editor.getBlock", ["uuid-1"]),
        (
            server.get_block,
            ("uuid-1", True),
            "logseq.Editor.getBlock",
            ["uuid-1", {"includeChildren": True}],
        ),
        (server.get_block_properties, ("uuid-1",), "logseq.Editor.getBlockProperties", ["uuid-1"]),
        (
            server.get_block_property,
            ("uuid-1", "priority"),
            "logseq.Editor.getBlockProperty",
            ["uuid-1", "priority"],
        ),
        (
            server.get_previous_sibling_block,
            ("uuid-1",),
            "logseq.Editor.getPreviousSiblingBlock",
            ["uuid-1"],
        ),
        (
            server.get_next_sibling_block,
            ("uuid-1",),
            "logseq.Editor.getNextSiblingBlock",
            ["uuid-1"],
        ),
        (server.search, ("needle",), "logseq.Editor.search", ["needle"]),
        (server.create_journal_page, ("2026-06-23",), "logseq.Editor.createJournalPage", ["2026-06-23"]),
        (server.rename_page, ("Old", "New"), "logseq.Editor.renamePage", ["Old", "New"]),
        (server.delete_page, ("Old",), "logseq.Editor.deletePage", ["Old"]),
        (server.remove_block, ("uuid-1",), "logseq.Editor.removeBlock", ["uuid-1"]),
        (server.new_block_uuid, (), "logseq.Editor.newBlockUUID", None),
        (
            server.set_block_collapsed,
            ("uuid-1", "toggle"),
            "logseq.Editor.setBlockCollapsed",
            ["uuid-1", "toggle"],
        ),
        (
            server.set_block_icon,
            ("uuid-1", "emoji", "rocket"),
            "logseq.Editor.setBlockIcon",
            ["uuid-1", "emoji", "rocket"],
        ),
        (server.remove_block_icon, ("uuid-1",), "logseq.Editor.removeBlockIcon", ["uuid-1"]),
        (
            server.upsert_block_property,
            ("uuid-1", "priority", "A"),
            "logseq.Editor.upsertBlockProperty",
            ["uuid-1", "priority", "A"],
        ),
        (
            server.remove_block_property,
            ("uuid-1", "priority"),
            "logseq.Editor.removeBlockProperty",
            ["uuid-1", "priority"],
        ),
        (server.remove_property, ("priority",), "logseq.Editor.removeProperty", ["priority"]),
        (server.create_tag, ("tag",), "logseq.Editor.createTag", ["tag"]),
        (server.create_tag, ("tag", "uuid-2"), "logseq.Editor.createTag", ["tag", {"uuid": "uuid-2"}]),
        (server.get_tag, ("tag",), "logseq.Editor.getTag", ["tag"]),
        (server.get_tags_by_name, ("tag",), "logseq.Editor.getTagsByName", ["tag"]),
        (server.get_tag_objects, ("tag",), "logseq.Editor.getTagObjects", ["tag"]),
        (
            server.add_block_tag,
            ("uuid-1", "tag-id"),
            "logseq.Editor.addBlockTag",
            ["uuid-1", "tag-id"],
        ),
        (
            server.remove_block_tag,
            ("uuid-1", "tag-id"),
            "logseq.Editor.removeBlockTag",
            ["uuid-1", "tag-id"],
        ),
        (
            server.add_tag_extends,
            ("tag-id", "parent"),
            "logseq.Editor.addTagExtends",
            ["tag-id", "parent"],
        ),
        (
            server.remove_tag_extends,
            ("tag-id", "parent"),
            "logseq.Editor.removeTagExtends",
            ["tag-id", "parent"],
        ),
        (
            server.add_tag_property,
            ("tag-id", "property"),
            "logseq.Editor.addTagProperty",
            ["tag-id", "property"],
        ),
        (
            server.remove_tag_property,
            ("tag-id", "property"),
            "logseq.Editor.removeTagProperty",
            ["tag-id", "property"],
        ),
        (server.list_asset_files, (), "logseq.Assets.listFilesOfCurrentGraph", []),
        (server.list_asset_files, ("pdf",), "logseq.Assets.listFilesOfCurrentGraph", ["pdf"]),
        (server.make_asset_url, ("assets/file.pdf",), "logseq.Assets.makeUrl", ["assets/file.pdf"]),
        (server.open_asset, ("assets/file.pdf",), "logseq.Assets.builtInOpen", ["assets/file.pdf"]),
        (server.git_exec, (["status"],), "logseq.Git.execCommand", [["status"]]),
        (server.git_load_ignore_file, (), "logseq.Git.loadIgnoreFile", None),
        (server.git_save_ignore_file, ("ignored",), "logseq.Git.saveIgnoreFile", ["ignored"]),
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


def test_datascript_query_includes_inputs(fake_client: FakeClient) -> None:
    server.datascript_query("[:find ?b :in $ ?name :where [?b :block/name ?name]]", ["home"])

    assert fake_client.calls == [
        (
            "logseq.DB.datascriptQuery",
            ["[:find ?b :in $ ?name :where [?b :block/name ?name]]", "home"],
        )
    ]


def test_create_page_uses_properties_and_redirect(fake_client: FakeClient) -> None:
    server.create_page("Project", {"type": "work"}, True)

    assert fake_client.calls == [
        ("logseq.Editor.createPage", ["Project", {"type": "work"}, {"redirect": True}])
    ]


def test_create_page_builds_options(fake_client: FakeClient) -> None:
    server.create_page(
        "Project",
        {"type": "work"},
        redirect=True,
        journal=False,
        format="markdown",
        custom_uuid="uuid-1",
        create_first_block=True,
    )

    assert fake_client.calls == [
        (
            "logseq.Editor.createPage",
            [
                "Project",
                {"type": "work"},
                {
                    "redirect": True,
                    "journal": False,
                    "format": "markdown",
                    "customUUID": "uuid-1",
                    "createFirstBlock": True,
                },
            ],
        )
    ]


def test_append_block_in_page_wraps_properties(fake_client: FakeClient) -> None:
    server.append_block_in_page("Project", "TODO ship", {"priority": "A"})

    assert fake_client.calls == [
        (
            "logseq.Editor.appendBlockInPage",
            ["Project", "TODO ship", {"properties": {"priority": "A"}}],
        )
    ]


def test_prepend_block_in_page_wraps_properties(fake_client: FakeClient) -> None:
    server.prepend_block_in_page("Project", "first", {"priority": "A"})

    assert fake_client.calls == [
        (
            "logseq.Editor.prependBlockInPage",
            ["Project", "first", {"properties": {"priority": "A"}}],
        )
    ]


def test_insert_block_builds_options(fake_client: FakeClient) -> None:
    server.insert_block(
        "uuid-1",
        "child",
        sibling=True,
        before=True,
        start=False,
        end=True,
        custom_uuid="uuid-2",
        properties={"k": "v"},
    )

    assert fake_client.calls == [
        (
            "logseq.Editor.insertBlock",
            [
                "uuid-1",
                "child",
                {
                    "sibling": True,
                    "before": True,
                    "start": False,
                    "end": True,
                    "customUUID": "uuid-2",
                    "properties": {"k": "v"},
                },
            ],
        )
    ]


def test_insert_batch_block(fake_client: FakeClient) -> None:
    server.insert_batch_block("uuid-1", [{"content": "a"}], sibling=True, before=True, keep_uuid=True)

    assert fake_client.calls == [
        (
            "logseq.Editor.insertBatchBlock",
            ["uuid-1", [{"content": "a"}], {"sibling": True, "before": True, "keepUUID": True}],
        )
    ]


def test_move_block(fake_client: FakeClient) -> None:
    server.move_block("source", "target", before=True, children=True)

    assert fake_client.calls == [
        ("logseq.Editor.moveBlock", ["source", "target", {"before": True, "children": True}])
    ]


def test_update_block(fake_client: FakeClient) -> None:
    server.update_block("uuid-1", "new content")

    assert fake_client.calls == [("logseq.Editor.updateBlock", ["uuid-1", "new content"])]


def test_update_block_with_properties(fake_client: FakeClient) -> None:
    server.update_block("uuid-1", "new content", {"priority": "A"})

    assert fake_client.calls == [
        ("logseq.Editor.updateBlock", ["uuid-1", "new content", {"properties": {"priority": "A"}}])
    ]


def test_upsert_property(fake_client: FakeClient) -> None:
    server.upsert_property("priority", {"type": "default"}, "Priority")

    assert fake_client.calls == [
        ("logseq.Editor.upsertProperty", ["priority", {"type": "default"}, {"name": "Priority"}])
    ]
