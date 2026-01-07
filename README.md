# Luma Events MCP Server

An MCP server for the [Luma Events API](https://docs.lu.ma/reference/getting-started-with-your-api). Create, update, and manage events and guests.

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
        "run",
        "--frozen",
        "--with",
        "mcp[cli]",
        "mcp",
        "run",
        "/path/to/luma.py"
      ],
      "env": {
        "LUMA_API_KEY": "your-api-key"
      }
    }
  }
}
```
