#!/usr/bin/env python3
"""Launcher script for mcp dev command."""
import sys

from mcp.cli import app

if __name__ == "__main__":
    sys.argv = ["mcp", "dev", "luma/mcp.py"]
    sys.exit(app())
