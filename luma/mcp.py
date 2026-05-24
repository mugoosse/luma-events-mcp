"""Luma MCP Server - Luma Events API integration."""

import argparse
import logging
import os
from collections.abc import Sequence

from mcp.server.fastmcp import FastMCP

from luma import read_tools
from luma.config import get_config
from luma.mcp_utils import register_tools_from_module

MCP_TRANSPORT = os.environ.get("MCP_TRANSPORT", "stdio")

# Configure logging (never use print for STDIO-based servers)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_mcp_server() -> FastMCP:
    server = FastMCP("luma")
    register_tools_from_module(server, read_tools)

    config = get_config()
    if config.writes_enabled:
        logger.info("Luma write tools are enabled, but no write module is installed.")

    return server


mcp = create_mcp_server()


def run_mcp_server(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Run the Luma MCP server with read-only mode enabled by default."
    )
    parser.add_argument(
        "--transport",
        default=MCP_TRANSPORT,
        help="MCP transport to use. Defaults to MCP_TRANSPORT or stdio.",
    )
    args = parser.parse_args(argv)
    mcp.run(transport=args.transport)
