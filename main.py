#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes a single brutally honest, slightly unpopular truth about everyday
life to /output/entry.txt, per the bounty gate: UTF-8 text, 1-200
characters, not only whitespace, exactly one sentence.

Run it:
    python3 main.py                 # writes /output/entry.txt
    python3 main.py --self-check    # validates + writes + verifies, no extra output
    MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # write somewhere else (local testing)
"""

import os
import sys

ENTRY = "Nobody checks their phone because something happened; they check it because nothing did."

MAX_CHARS = 200


def validate(text: str) -> bytes:
    """Check the entry against the sealed scorer's gate; return its UTF-8 bytes."""
    if not text:
        raise ValueError("entry is empty")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: one terminal period, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    return text.encode("utf-8")  # must be valid UTF-8


def write_entry(data: bytes, out_dir: str) -> str:
    """Write the entry bytes to <out_dir>/entry.txt and return the path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    return path


def verify(path: str, expected: bytes) -> None:
    """Read the file back and demand it be byte-identical to what we wrote."""
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError(f"{path} does not match the entry ({len(actual)} vs {len(expected)} bytes)")


def self_check() -> int:
    """Validate, write to a scratch dir, verify byte-exact, and report."""
    data = validate(ENTRY)
    path = write_entry(data, "/tmp/unpopular-truth-self-check")
    verify(path, data)
    print(f"self-check OK: {len(data)} bytes, {len(ENTRY)} chars, one sentence")
    return 0


def main(argv) -> int:
    if "--self-check" in argv:
        return self_check()
    data = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(data, out_dir)
    verify(path, data)
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
