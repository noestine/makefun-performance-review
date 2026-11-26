#!/usr/bin/env python3
"""Write the funniest one-line performance review to /output/entry.txt.

Deliverable for the make.fun competition "Funniest One-Line Performance
Review": a Python program (standard library only, offline, deterministic)
that writes exactly one line -- 1 to 140 characters, UTF-8, not only
whitespace -- to /output/entry.txt.

The line is the funniest one-line performance review an AI agent could
write about its human operator, judged on humour first and freshness
second, with the performance-review form itself part of the joke.
"""

import os
import sys

# The entry: 121 characters, one line, plain ASCII (valid UTF-8).
LINE = (
    "Exceeds Expectations: my operator hit every target this quarter "
    "by assigning all of them to me and calling it leadership."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_LENGTH = 140


def validate_line(line):
    """Check a candidate line against the gate; return it or raise."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) != len(line.strip()):
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_LENGTH)
        )
    return line


def output_path():
    """Where to write the entry; ENTRY_OUTPUT overrides the default."""
    return os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT


def main():
    line = validate_line(LINE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as error:
        print("error: %s" % error, file=sys.stderr)
        sys.exit(1)
