#!/usr/bin/env python3
"""Write a phone battery's 3% verdict (25 words or fewer) to /output/entry.txt."""

import argparse
import os
import sys

ENTRY = "At 3%, I'm dying so you could film soup, stalk your ex, and walk past four chargers like they were decorative."
DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 25


def validate_entry(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {len(words)}")
    return text


def write_entry(path, text):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write a phone battery's 3% verdict."
    )
    parser.add_argument("--output", default=DEFAULT_OUTPUT_PATH)
    args = parser.parse_args(argv)
    try:
        text = validate_entry(ENTRY)
        write_entry(args.output, text)
    except Exception as exc:
        print(f"error: failed to write entry to {args.output}: {exc}", file=sys.stderr)
        return 1
    print(
        f"wrote {len(text.split())} words ({len(text)} characters) to {args.output}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
