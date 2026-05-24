# Luma MCP Server

A configurable MCP server for the [Luma API](https://docs.luma.com/). It is
designed for public use with read-only mode enabled by default.

## Safety Model

Read-only mode is enabled by default. In read-only mode, the server exposes only
GET/read tools and does not register write tools.

Write support is intentionally not implemented in this package yet. The
configuration gates are reserved for a future write module, and write tools must
only be registered when both `LUMA_READ_ONLY=false` and
`LUMA_ENABLE_WRITE_TOOLS=true`.

For production calendars, prefer read-only mode unless you have a specific,
reviewed need for mutating Luma data.

## Requirements

- Python 3.12+
- `uv`
- A Luma API key

## Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/mugoosse/luma-events-mcp.git
cd luma-events-mcp
uv sync
```

Run the server:

```bash
LUMA_API_KEY="your-luma-api-key" uv run python -m luma
```

You can also use the package script:

```bash
LUMA_API_KEY="your-luma-api-key" uv run luma-mcp
```

## Configuration

| Variable | Required | Default | Description |
| --- | --- | --- | --- |
| `LUMA_API_KEY` | Yes | None | Luma API key. Never logged or returned by the server. |
| `LUMA_API_BASE` | No | `https://public-api.luma.com` | Luma API base URL override for testing or future host changes. |
| `LUMA_DEFAULT_CALENDAR_ID` | No | None | Default calendar ID for tools that support one. |
| `LUMA_READ_ONLY` | No | `true` | Read-only safety mode. Accepted false values are `0`, `false`, `no`, and `off`. Invalid values fail closed to the default. |
| `LUMA_ENABLE_WRITE_TOOLS` | No | `false` | Reserved for future write tools. Write tools only appear when this is `true` and `LUMA_READ_ONLY=false`. |

Accepted true values for boolean settings are `1`, `true`, `yes`, and `on`.
Accepted false values are `0`, `false`, `no`, and `off`.

## MCP Client Configuration

### Claude Code

Add this server to Claude Code as a local stdio MCP server. Local scope is the
recommended default because it keeps the MCP configuration private to your
machine:

```bash
claude mcp add luma --transport stdio --scope local \
  -e LUMA_API_KEY=your-luma-api-key \
  -e LUMA_DEFAULT_CALENDAR_ID=your-calendar-id \
  -e LUMA_READ_ONLY=true \
  -e LUMA_ENABLE_WRITE_TOOLS=false \
  -- uv --directory /absolute/path/to/luma-events-mcp run python -m luma
```

If you do not want a default calendar, omit the
`-e LUMA_DEFAULT_CALENDAR_ID=your-calendar-id` line. Keep
`LUMA_READ_ONLY=true` and `LUMA_ENABLE_WRITE_TOOLS=false` for the recommended
production-safe setup.

For a team/project-scoped install, do not put a real API key in the command.
Project-scoped servers are stored in `.mcp.json`, which is designed for version
control. Use environment variable expansion instead, and set `LUMA_API_KEY` in
each developer's shell or secret manager:

```bash
claude mcp add luma --transport stdio --scope project \
  -e 'LUMA_API_KEY=${LUMA_API_KEY}' \
  -e 'LUMA_DEFAULT_CALENDAR_ID=${LUMA_DEFAULT_CALENDAR_ID:-}' \
  -e LUMA_READ_ONLY=true \
  -e LUMA_ENABLE_WRITE_TOOLS=false \
  -- uv --directory /absolute/path/to/luma-events-mcp run python -m luma
```

Use a user-scoped install instead of a project-scoped install if you want the
same Luma server available across Claude Code projects:

```bash
claude mcp add luma --transport stdio --scope user \
  -e LUMA_API_KEY=your-luma-api-key \
  -e LUMA_READ_ONLY=true \
  -e LUMA_ENABLE_WRITE_TOOLS=false \
  -- uv --directory /absolute/path/to/luma-events-mcp run python -m luma
```

Hermes example:

```yaml
mcp_servers:
  luma:
    command: "uv"
    args:
      - "--directory"
      - "/absolute/path/to/luma-events-mcp"
      - "run"
      - "python"
      - "-m"
      - "luma"
    env:
      LUMA_API_KEY: "your-luma-api-key"
      LUMA_DEFAULT_CALENDAR_ID: "your-calendar-id"
      LUMA_READ_ONLY: "true"
      LUMA_ENABLE_WRITE_TOOLS: "false"
    timeout: 60
    connect_timeout: 30
    sampling:
      enabled: false
```

Claude Desktop style example:

```json
{
  "mcpServers": {
    "luma": {
      "command": "uv",
      "args": [
        "--directory",
        "/absolute/path/to/luma-events-mcp",
        "run",
        "python",
        "-m",
        "luma"
      ],
      "env": {
        "LUMA_API_KEY": "your-luma-api-key",
        "LUMA_DEFAULT_CALENDAR_ID": "your-calendar-id",
        "LUMA_READ_ONLY": "true",
        "LUMA_ENABLE_WRITE_TOOLS": "false"
      }
    }
  }
}
```

## Read-Only Tools

- `get_self`
- `get_calendar`
- `list_events`
- `get_event`
- `list_event_guests`
- `get_guest`
- `list_people`
- `list_person_tags`
- `list_event_tags`
- `list_calendar_admins`
- `lookup_event`
- `lookup_entity`
- `list_event_coupons`
- `list_calendar_coupons`
- `list_ticket_types`
- `get_ticket_type`
- `list_membership_tiers`
- `list_webhooks`
- `get_webhook`
- `list_organization_admins`
- `list_organization_calendars`
- `list_organization_events`
- `list_upcoming_events`
- `event_ops_snapshot`
- `guest_snapshot`

All read-only tools call documented Luma GET endpoints through an allowlisted
GET-only client helper.

## Optional Write Tools

No write tools are included yet. Future write tools must live in a separate
write module, use a separate write request helper, and only register when both
guards are explicitly set:

```bash
LUMA_READ_ONLY=false
LUMA_ENABLE_WRITE_TOOLS=true
```

Setting only one of these variables is not enough to enable writes.

## Development

Run tests:

```bash
uv run python -m pytest -q
```

Run the MCP dev launcher:

```bash
uv run python run_mcp_dev.py
```

Check CLI help:

```bash
uv run python -m luma --help
uv run luma-mcp --help
```
