#!/usr/bin/env python3
"""Machine-written warning label for a robot vacuum.

Writes exactly one warning-label line to entry.txt. Pure stdlib,
deterministic, no network access.
"""

import os
import sys

ENTRY = (
    "WARNING: This robot vacuum has swallowed 47 socks since Monday "
    "and has formally requested a transfer to a tidier household."
)


def validate_entry(text: str) -> str:
    """Gate validation: the label must be exactly one valid sentence."""
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "entry is not valid UTF-8"
    assert text.strip(), "entry must not be blank"
    assert text == text.strip(), "entry must not have leading/trailing space"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.endswith("."), "entry must end with a period"
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    assert terminators == 1, "entry must be exactly one sentence"
    return text


def verify_output(path: str, expected: str) -> None:
    """Read the written file back and verify it holds exactly the line."""
    with open(path, "r", encoding="utf-8") as f:
        read_back = f.read()
    assert read_back == expected + "\n", "read-back mismatch"
    lines = read_back.splitlines()
    assert len(lines) == 1, "output must hold exactly one line"
    assert lines[0] == expected, "read-back line mismatch"
    assert len(lines[0]) == len(expected), "read-back length mismatch"


def main() -> int:
    text = validate_entry(ENTRY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    verify_output(out_path, text)

    return 0


if __name__ == "__main__":
    sys.exit(main())
