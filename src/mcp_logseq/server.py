from __future__ import annotations

import argparse
import json
from typing import Any

from mcp.server.fastmcp import FastMCP

from .client import LogseqClient
from .config import load_settings
from .mcp_config import build_mcp_config


mcp = FastMCP("logseq")


def _client() -> LogseqClient:
    settings = load_settings()
    return LogseqClient(
        api_url=settings.api_url,
        token=settings.token,
        timeout=settings.timeout,
    )


@mcp.tool()
def logseq_call(method: str, args: list[Any] | None = None) -> Any:
    """Call any Logseq API method, for example logseq.Editor.getCurrentPage."""
    return _client().call(method, args)


def _drop_none(options: dict[str, Any]) -> dict[str, Any]:
    return {key: value for key, value in options.items() if value is not None}


@mcp.tool()
def get_current_graph() -> Any:
    """Return metadata for the current Logseq graph."""
    return _client().call("logseq.App.getCurrentGraph")


@mcp.tool()
def get_current_graph_configs(keys: list[str] | None = None) -> Any:
    """Return current graph config values. Pass keys to read specific config entries."""
    return _client().call("logseq.App.getCurrentGraphConfigs", keys or [])


@mcp.tool()
def get_current_graph_favorites() -> Any:
    """Return favorites for the current graph."""
    return _client().call("logseq.App.getCurrentGraphFavorites")


@mcp.tool()
def get_current_graph_recent() -> Any:
    """Return recent pages for the current graph."""
    return _client().call("logseq.App.getCurrentGraphRecent")


@mcp.tool()
def get_current_graph_templates() -> Any:
    """Return templates for the current graph."""
    return _client().call("logseq.App.getCurrentGraphTemplates")


@mcp.tool()
def get_user_configs() -> Any:
    """Return Logseq user configuration."""
    return _client().call("logseq.App.getUserConfigs")


@mcp.tool()
def get_app_info(key: str | None = None) -> Any:
    """Return Logseq app info, optionally for a specific key."""
    return _client().call("logseq.App.getInfo", [key] if key else [])


@mcp.tool()
def check_current_is_db_graph() -> Any:
    """Return whether the current graph is a DB graph."""
    return _client().call("logseq.App.checkCurrentIsDbGraph")


@mcp.tool()
def get_current_page() -> Any:
    """Return the page currently open in Logseq."""
    return _client().call("logseq.Editor.getCurrentPage")


@mcp.tool()
def get_current_block() -> Any:
    """Return the current block being edited or selected in Logseq."""
    return _client().call("logseq.Editor.getCurrentBlock")


@mcp.tool()
def get_current_page_blocks_tree() -> Any:
    """Fetch the current page's block tree."""
    return _client().call("logseq.Editor.getCurrentPageBlocksTree")


@mcp.tool()
def get_all_pages(repo: str | None = None) -> Any:
    """Return all pages in the current graph, or in the provided repo."""
    return _client().call("logseq.Editor.getAllPages", [repo] if repo else [])


@mcp.tool()
def get_all_tags() -> Any:
    """Return all tags in the current graph."""
    return _client().call("logseq.Editor.getAllTags")


@mcp.tool()
def get_all_properties() -> Any:
    """Return all properties in the current graph."""
    return _client().call("logseq.Editor.getAllProperties")


@mcp.tool()
def get_page(page_name: str, include_children: bool | None = None) -> Any:
    """Fetch a Logseq page by name or UUID."""
    args: list[Any] = [page_name]
    if include_children is not None:
        args.append({"includeChildren": include_children})
    return _client().call("logseq.Editor.getPage", args)


@mcp.tool()
def get_page_blocks_tree(page_name: str) -> Any:
    """Fetch a page's block tree by page name."""
    return _client().call("logseq.Editor.getPageBlocksTree", [page_name])


@mcp.tool()
def get_page_linked_references(page_name: str) -> Any:
    """Fetch linked references for a page."""
    return _client().call("logseq.Editor.getPageLinkedReferences", [page_name])


@mcp.tool()
def get_page_properties(page_name: str) -> Any:
    """Fetch properties for a page."""
    return _client().call("logseq.Editor.getPageProperties", [page_name])


@mcp.tool()
def get_pages_from_namespace(namespace: str) -> Any:
    """Fetch flattened pages from a namespace."""
    return _client().call("logseq.Editor.getPagesFromNamespace", [namespace])


@mcp.tool()
def get_pages_tree_from_namespace(namespace: str) -> Any:
    """Fetch namespace pages as a tree."""
    return _client().call("logseq.Editor.getPagesTreeFromNamespace", [namespace])


@mcp.tool()
def get_block(block_uuid: str, include_children: bool | None = None) -> Any:
    """Fetch a block by UUID."""
    args: list[Any] = [block_uuid]
    if include_children is not None:
        args.append({"includeChildren": include_children})
    return _client().call("logseq.Editor.getBlock", args)


@mcp.tool()
def get_block_properties(block_uuid: str) -> Any:
    """Fetch all properties for a block."""
    return _client().call("logseq.Editor.getBlockProperties", [block_uuid])


@mcp.tool()
def get_block_property(block_uuid: str, key: str) -> Any:
    """Fetch one property for a block."""
    return _client().call("logseq.Editor.getBlockProperty", [block_uuid, key])


@mcp.tool()
def get_previous_sibling_block(block_uuid: str) -> Any:
    """Fetch a block's previous sibling."""
    return _client().call("logseq.Editor.getPreviousSiblingBlock", [block_uuid])


@mcp.tool()
def get_next_sibling_block(block_uuid: str) -> Any:
    """Fetch a block's next sibling."""
    return _client().call("logseq.Editor.getNextSiblingBlock", [block_uuid])


@mcp.tool()
def search(query: str) -> Any:
    """Search the current Logseq graph."""
    return _client().call("logseq.Editor.search", [query])


@mcp.tool()
def query(datalog_query: str, inputs: list[Any] | None = None) -> Any:
    """Run a Logseq Datalog query with optional inputs."""
    return _client().call("logseq.DB.q", [datalog_query, *(inputs or [])])


@mcp.tool()
def datascript_query(datascript_query: str, inputs: list[Any] | None = None) -> Any:
    """Run a Datascript query with optional inputs."""
    return _client().call("logseq.DB.datascriptQuery", [datascript_query, *(inputs or [])])


@mcp.tool()
def create_page(
    page_name: str,
    properties: dict[str, Any] | None = None,
    redirect: bool | None = None,
    journal: bool | None = None,
    format: str | None = None,
    custom_uuid: str | None = None,
    create_first_block: bool | None = None,
) -> Any:
    """Create a Logseq page."""
    options = _drop_none(
        {
            "redirect": redirect,
            "journal": journal,
            "format": format,
            "customUUID": custom_uuid,
            "createFirstBlock": create_first_block,
        }
    )
    return _client().call("logseq.Editor.createPage", [page_name, properties or {}, options])


@mcp.tool()
def create_journal_page(date: str) -> Any:
    """Create a journal page for a date string accepted by Logseq."""
    return _client().call("logseq.Editor.createJournalPage", [date])


@mcp.tool()
def rename_page(old_name: str, new_name: str) -> Any:
    """Rename a Logseq page."""
    return _client().call("logseq.Editor.renamePage", [old_name, new_name])


@mcp.tool()
def delete_page(page_name: str) -> Any:
    """Delete a Logseq page."""
    return _client().call("logseq.Editor.deletePage", [page_name])


@mcp.tool()
def append_block_in_page(
    page_name: str,
    content: str,
    properties: dict[str, Any] | None = None,
) -> Any:
    """Append a block to a page."""
    options = {"properties": properties or {}}
    return _client().call("logseq.Editor.appendBlockInPage", [page_name, content, options])


@mcp.tool()
def prepend_block_in_page(
    page_name: str,
    content: str,
    properties: dict[str, Any] | None = None,
) -> Any:
    """Prepend a block to a page."""
    options = {"properties": properties or {}}
    return _client().call("logseq.Editor.prependBlockInPage", [page_name, content, options])


@mcp.tool()
def insert_block(
    target_block_uuid: str,
    content: str,
    sibling: bool = False,
    before: bool = False,
    start: bool | None = None,
    end: bool | None = None,
    custom_uuid: str | None = None,
    properties: dict[str, Any] | None = None,
) -> Any:
    """Insert a block under or near an existing block."""
    options = _drop_none(
        {
            "sibling": sibling,
            "before": before,
            "start": start,
            "end": end,
            "customUUID": custom_uuid,
            "properties": properties or {},
        }
    )
    return _client().call("logseq.Editor.insertBlock", [target_block_uuid, content, options])


@mcp.tool()
def insert_batch_block(
    target_block_uuid: str,
    batch: list[dict[str, Any]] | dict[str, Any],
    sibling: bool = False,
    before: bool = False,
    keep_uuid: bool = False,
) -> Any:
    """Insert multiple blocks under or near an existing block."""
    options = {"sibling": sibling, "before": before, "keepUUID": keep_uuid}
    return _client().call("logseq.Editor.insertBatchBlock", [target_block_uuid, batch, options])


@mcp.tool()
def move_block(
    source_block_uuid: str,
    target_block_uuid: str,
    before: bool = False,
    children: bool = False,
) -> Any:
    """Move a block relative to another block."""
    options = {"before": before, "children": children}
    return _client().call("logseq.Editor.moveBlock", [source_block_uuid, target_block_uuid, options])


@mcp.tool()
def update_block(block_uuid: str, content: str, properties: dict[str, Any] | None = None) -> Any:
    """Update a block's content by UUID."""
    args: list[Any] = [block_uuid, content]
    if properties is not None:
        args.append({"properties": properties})
    return _client().call("logseq.Editor.updateBlock", args)


@mcp.tool()
def remove_block(block_uuid: str) -> Any:
    """Remove a block by UUID."""
    return _client().call("logseq.Editor.removeBlock", [block_uuid])


@mcp.tool()
def new_block_uuid() -> Any:
    """Create a new UUID string suitable for a Logseq block."""
    return _client().call("logseq.Editor.newBlockUUID")


@mcp.tool()
def set_block_collapsed(block_uuid: str, flag: bool | str) -> Any:
    """Set a block collapsed flag. Use true, false, or 'toggle'."""
    return _client().call("logseq.Editor.setBlockCollapsed", [block_uuid, flag])


@mcp.tool()
def set_block_icon(block_uuid: str, icon_type: str, icon_name: str) -> Any:
    """Set a block icon. icon_type is usually 'emoji' or 'tabler-icon'."""
    return _client().call("logseq.Editor.setBlockIcon", [block_uuid, icon_type, icon_name])


@mcp.tool()
def remove_block_icon(block_uuid: str) -> Any:
    """Remove a block icon."""
    return _client().call("logseq.Editor.removeBlockIcon", [block_uuid])


@mcp.tool()
def upsert_block_property(block_uuid: str, key: str, value: Any) -> Any:
    """Create or update a block property."""
    return _client().call("logseq.Editor.upsertBlockProperty", [block_uuid, key, value])


@mcp.tool()
def remove_block_property(block_uuid: str, key: str) -> Any:
    """Remove a block property."""
    return _client().call("logseq.Editor.removeBlockProperty", [block_uuid, key])


@mcp.tool()
def upsert_property(
    key: str,
    schema: dict[str, Any] | None = None,
    name: str | None = None,
) -> Any:
    """Create or update a graph property schema."""
    args: list[Any] = [key, schema or {}]
    if name is not None:
        args.append({"name": name})
    return _client().call("logseq.Editor.upsertProperty", args)


@mcp.tool()
def remove_property(key: str) -> Any:
    """Remove a graph property."""
    return _client().call("logseq.Editor.removeProperty", [key])


@mcp.tool()
def create_tag(tag_name: str, uuid: str | None = None) -> Any:
    """Create a tag."""
    args: list[Any] = [tag_name]
    if uuid is not None:
        args.append({"uuid": uuid})
    return _client().call("logseq.Editor.createTag", args)


@mcp.tool()
def get_tag(name_or_ident: str | int) -> Any:
    """Fetch a tag by name or identity."""
    return _client().call("logseq.Editor.getTag", [name_or_ident])


@mcp.tool()
def get_tags_by_name(tag_name: str) -> Any:
    """Fetch tags matching a name."""
    return _client().call("logseq.Editor.getTagsByName", [tag_name])


@mcp.tool()
def get_tag_objects(name_or_ident: str) -> Any:
    """Fetch objects tagged by a tag."""
    return _client().call("logseq.Editor.getTagObjects", [name_or_ident])


@mcp.tool()
def add_block_tag(block_uuid: str, tag_id: str) -> Any:
    """Add a tag to a block."""
    return _client().call("logseq.Editor.addBlockTag", [block_uuid, tag_id])


@mcp.tool()
def remove_block_tag(block_uuid: str, tag_id: str) -> Any:
    """Remove a tag from a block."""
    return _client().call("logseq.Editor.removeBlockTag", [block_uuid, tag_id])


@mcp.tool()
def add_tag_extends(tag_id: str, parent_tag_id_or_name: str) -> Any:
    """Make a tag extend another tag."""
    return _client().call("logseq.Editor.addTagExtends", [tag_id, parent_tag_id_or_name])


@mcp.tool()
def remove_tag_extends(tag_id: str, parent_tag_id_or_name: str) -> Any:
    """Remove a tag extension relationship."""
    return _client().call("logseq.Editor.removeTagExtends", [tag_id, parent_tag_id_or_name])


@mcp.tool()
def add_tag_property(tag_id: str, property_id_or_name: str) -> Any:
    """Add a property to a tag."""
    return _client().call("logseq.Editor.addTagProperty", [tag_id, property_id_or_name])


@mcp.tool()
def remove_tag_property(tag_id: str, property_id_or_name: str) -> Any:
    """Remove a property from a tag."""
    return _client().call("logseq.Editor.removeTagProperty", [tag_id, property_id_or_name])


@mcp.tool()
def list_asset_files(exts: str | list[str] | None = None) -> Any:
    """List asset files in the current graph, optionally filtered by extension."""
    return _client().call("logseq.Assets.listFilesOfCurrentGraph", [exts] if exts else [])


@mcp.tool()
def make_asset_url(path: str) -> Any:
    """Create a Logseq asset URL for a graph-relative asset path."""
    return _client().call("logseq.Assets.makeUrl", [path])


@mcp.tool()
def open_asset(path: str) -> Any:
    """Ask Logseq to open an asset path with its built-in opener."""
    return _client().call("logseq.Assets.builtInOpen", [path])


@mcp.tool()
def git_exec(args: list[str]) -> Any:
    """Run a Logseq Git command."""
    return _client().call("logseq.Git.execCommand", [args])


@mcp.tool()
def git_load_ignore_file() -> Any:
    """Load the current graph's Git ignore file."""
    return _client().call("logseq.Git.loadIgnoreFile")


@mcp.tool()
def git_save_ignore_file(content: str) -> Any:
    """Save the current graph's Git ignore file."""
    return _client().call("logseq.Git.saveIgnoreFile", [content])


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="stdio MCP server for the Logseq HTTP API")
    parser.add_argument(
        "--print-config",
        action="store_true",
        help="print a ready-to-copy MCP client configuration and exit",
    )
    args = parser.parse_args(argv)

    if args.print_config:
        print(json.dumps(build_mcp_config(), indent=2))
        return

    load_settings()
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
