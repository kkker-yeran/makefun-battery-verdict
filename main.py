#!/usr/bin/env python3
"""Battery verdict entry writer."""

import argparse
import os
import sys
from pathlib import Path

ENTRY = "I'm at 3% because you filmed soup, stalked your ex, ignored four chargers, and called this a personality. Charge me or bury us both."


def validate(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    words = text.split()
    if len(words) > 25:
        raise ValueError("entry must be at most 25 words")
    return text


def write_entry(output: str | Path, text: str = ENTRY) -> Path:
    validated = validate(text)
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(validated + "\n", encoding="utf-8")
    os.chmod(path, 0o644)
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write the battery verdict entry.")
    parser.add_argument("--output", default="/output/entry.txt", help="Output file path")
    args = parser.parse_args(argv)
    try:
        path = write_entry(args.output, ENTRY)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"entry: {len(ENTRY.split())} words -> {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
