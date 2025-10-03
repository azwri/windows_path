#!/usr/bin/env python3
"""Compatibility wrapper that forwards to the ``windows_path`` CLI."""

from windows_path.cli import main


if __name__ == "__main__":
    raise SystemExit(main())