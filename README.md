# mcp-logseq

Python stdio MCP server for the Logseq local HTTP API.

## Requirements

- Python 3.11+
- Logseq desktop with the HTTP API enabled
- A Logseq API token

In Logseq, enable the HTTP API from settings and copy the token. The server calls Logseq at `http://127.0.0.1:12315/api` by default.

## Install

```bash
python -m venv .venv
.venv/bin/pip install -e ".[dev]"
```

## Configure in Codex

From this project directory, install the package and add the stdio MCP server to Codex:

```bash
python -m venv .venv
.venv/bin/pip install -e .
codex mcp add logseq \
  --env LOGSEQ_API_TOKEN=your-token \
  --env LOGSEQ_API_URL=http://127.0.0.1:12315/api \
  -- "$(pwd)/.venv/bin/mcp-logseq"
```

Replace `your-token` with the token from Logseq. After adding it, restart Codex so the new MCP server is loaded.

If you prefer to edit the config manually, generate the JSON form from this checkout:

```bash
.venv/bin/mcp-logseq --print-config
```

The server is stdio-only for MCP clients. The `LOGSEQ_API_URL` value is the local Logseq HTTP API that this stdio server calls behind the scenes.

### Logseq Setup

1. Open Logseq desktop.
2. Enable the HTTP API in Logseq settings.
3. Copy the API token.
4. Use that token as `LOGSEQ_API_TOKEN` in the `codex mcp add` command.
5. Keep Logseq running while using the MCP server.

## Run

```bash
LOGSEQ_API_TOKEN=your-token mcp-logseq
```

The server uses stdio transport by default. Do not run it behind an HTTP server for MCP clients that expect stdio.

Optional environment variables:

- `LOGSEQ_API_URL`: full API URL, default `http://127.0.0.1:12315/api`
- `LOGSEQ_TIMEOUT`: request timeout in seconds, default `15`

## Test

Run the full local test suite:

```bash
.venv/bin/python -m pytest
```

The suite covers the Logseq HTTP client, environment loading, MCP config generation, stdio startup, and every exported server tool's Logseq API method/argument mapping.

## MCP Client Config

Generate a ready-to-copy config from this checkout:

```bash
.venv/bin/mcp-logseq --print-config
```

Then paste the JSON into your MCP client's config. A static example is also available in `mcp.example.json`.

```json
{
  "mcpServers": {
    "logseq": {
      "command": "/absolute/path/to/mcp-logseq/.venv/bin/mcp-logseq",
      "args": [],
      "env": {
        "LOGSEQ_API_TOKEN": "your-token",
        "LOGSEQ_API_URL": "http://127.0.0.1:12315/api"
      }
    }
  }
}
```

## Tools

- `logseq_call`: call any Logseq API method by name.
- `get_current_page`: return the page currently open in Logseq.
- `get_page`: fetch a page by name.
- `get_page_blocks_tree`: fetch a page's block tree.
- `get_block`: fetch a block by UUID.
- `search`: search the graph.
- `query`: run a Datalog query with optional inputs.
- `create_page`: create a page.
- `append_block_in_page`: append a block to a page.
- `insert_block`: insert a block relative to an existing block.
- `update_block`: update a block's content.
- `remove_block`: remove a block.

Tools that modify the graph are intentionally direct wrappers around Logseq's API. Use them with explicit page names, UUIDs, and content.
