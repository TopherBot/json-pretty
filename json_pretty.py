#!/usr/bin/env python3
"""json_pretty – Tiny JSON pretty‑printer CLI.

Features:
- Reads JSON from a file path argument or STDIN.
- Outputs indented JSON (default 4 spaces).
- Optional colourised output using ANSI escape codes.
- Graceful error handling with clear messages.

Usage examples:
    python3 json_pretty.py data.json
    cat data.json | python3 json_pretty.py
    python3 json_pretty.py --no-color data.json
"""

import argparse
import json
import sys
from typing import Any

# ANSI colour codes (simple, safe for most terminals)
_COLOR_RESET = "\033[0m"
_COLOR_KEY = "\033[1;36m"   # bold cyan
_COLOR_STRING = "\033[0;32m"  # green
_COLOR_NUMBER = "\033[0;33m"  # yellow
_COLOR_BOOL = "\033[0;35m"    # magenta
_COLOR_NULL = "\033[1;31m"   # bright red


def colourise(value: Any, indent: int = 0) -> str:
    """Recursively colourise a JSON value.
    Returns a string with ANSI colour codes applied.
    """
    space = " " * indent
    if isinstance(value, dict):
        items = []
        for k, v in value.items():
            coloured_key = f"{_COLOR_KEY}\"{k}\"{_COLOR_RESET}"
            coloured_val = colourise(v, indent + 4)
            items.append(f"{space}    {coloured_key}: {coloured_val}")
        inner = ",\n".join(items)
        return f"{{\n{inner}\n{space}}}"
    if isinstance(value, list):
        items = [colourise(v, indent + 4) for v in value]
        inner = ",\n".join(f"{space}    {i}" for i in items)
        return f"[\n{inner}\n{space}]"
    if isinstance(value, str):
        return f"{_COLOR_STRING}\"{value}\"{_COLOR_RESET}"
    if isinstance(value, (int, float)):
        return f"{_COLOR_NUMBER}{value}{_COLOR_RESET}"
    if isinstance(value, bool):
        return f"{_COLOR_BOOL}{str(value).lower()}{_COLOR_RESET}"
    if value is None:
        return f"{_COLOR_NULL}null{_COLOR_RESET}"
    # Fallback – should not occur
    return json.dumps(value)


def load_json(source: str | None) -> Any:
    """Load JSON from a file or STDIN.
    Raises SystemExit with a friendly error if parsing fails.
    """
    try:
        if source is None or source == "-":
            raw = sys.stdin.read()
        else:
            with open(source, "r", encoding="utf-8") as f:
                raw = f.read()
        return json.loads(raw)
    except FileNotFoundError:
        sys.exit(f"Error: File not found – {source}")
    except json.JSONDecodeError as exc:
        sys.exit(f"Error: Invalid JSON – {exc.msg} (line {exc.lineno}, column {exc.colno})")
    except Exception as exc:
        sys.exit(f"Unexpected error while reading JSON: {exc}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Pretty‑print JSON with optional colour output.")
    parser.add_argument("source", nargs="?", default=None, help="Path to JSON file (default: STDIN). Use '-' to force STDIN.")
    parser.add_argument("-c", "--no-color", action="store_true", help="Disable colourised output.")
    args = parser.parse_args()

    data = load_json(args.source)

    if args.no_color:
        # Use the standard library pretty‑print (no colour)
        json.dump(data, sys.stdout, indent=4, ensure_ascii=False)
        sys.stdout.write("\n")
    else:
        # Colourised output – we manually format with indentation.
        coloured = colourise(data)
        sys.stdout.write(coloured + "\n")


if __name__ == "__main__":
    main()
