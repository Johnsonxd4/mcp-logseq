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


@mcp.tool()
def get_current_page() -> Any:
    """Return the page currently open in Logseq."""
    return _client().call("logseq.Editor.getCurrentPage")


@mcp.tool()
def get_page(page_name: str) -> Any:
    """Fetch a Logseq page by name."""
    return _client().call("logseq.Editor.getPage", [page_name])


@mcp.tool()
def get_page_blocks_tree(page_name: str) -> Any:
    """Fetch a page's block tree by page name."""
    return _client().call("logseq.Editor.getPageBlocksTree", [page_name])


@mcp.tool()
def get_block(block_uuid: str) -> Any:
    """Fetch a block by UUID."""
    return _client().call("logseq.Editor.getBlock", [block_uuid])


@mcp.tool()
def search(query: str) -> Any:
    """Search the current Logseq graph."""
    return _client().call("logseq.Editor.search", [query])


@mcp.tool()
def query(datalog_query: str, inputs: list[Any] | None = None) -> Any:
    """Run a Logseq Datalog query with optional inputs."""
    return _client().call("logseq.DB.q", [datalog_query, *(inputs or [])])


@mcp.tool()
def create_page(page_name: str, properties: dict[str, Any] | None = None, redirect: bool = False) -> Any:
    """Create a Logseq page."""
    return _client().call("logseq.Editor.createPage", [page_name, properties or {}, redirect])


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
def insert_block(
    target_block_uuid: str,
    content: str,
    sibling: bool = False,
    before: bool = False,
    properties: dict[str, Any] | None = None,
) -> Any:
    """Insert a block under or near an existing block."""
    options = {
        "sibling": sibling,
        "before": before,
        "properties": properties or {},
    }
    return _client().call("logseq.Editor.insertBlock", [target_block_uuid, content, options])


@mcp.tool()
def update_block(block_uuid: str, content: str) -> Any:
    """Update a block's content by UUID."""
    return _client().call("logseq.Editor.updateBlock", [block_uuid, content])


@mcp.tool()
def remove_block(block_uuid: str) -> Any:
    """Remove a block by UUID."""
    return _client().call("logseq.Editor.removeBlock", [block_uuid])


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
