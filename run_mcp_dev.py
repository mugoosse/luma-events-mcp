#!/usr/bin/env python3
"""Launcher script for mcp dev command."""
import sys
from mcp.cli import app

if __name__ == "__main__":
    # Set up argv to run: mcp dev luma.py
    sys.argv = ["mcp", "dev", "luma.py"]
    sys.exit(app())

