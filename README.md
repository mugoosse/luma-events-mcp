# Luma Events MCP Server

An MCP server for the [Luma Events API](https://docs.lu.ma/reference/getting-started-with-your-api). Create, update, and manage events and guests.

## Current Status

This server works well for managing and tweaking existing events. However, event creation has limited options—some settings like registration mode (approval required vs. open registration) aren't yet exposed. Event duplication is also not currently supported.

Contributions welcome to expand the available event settings.

## Requirements

- Python 3.12+
- [Luma API key](https://lu.ma) (requires Luma Plus subscription)

## Development

```bash
uv run mcp dev luma.py
```

## Installation

Add to your MCP client config:

```json
{
  "mcpServers": {
    "luma-events": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/luma",
        "run",
        "python",
        "-m",
        "luma"
      ],
      "env": {
        "LUMA_API_KEY": "your-api-key"
      }
    }
  }
}
```
