#!/usr/bin/env python3
"""Write a one-line bathroom-mirror note to /output/entry.txt.

Stdlib only and deterministic: the same line on every run.
Falls back to ./output/entry.txt when /output is not writable
(local runs outside the grading sandbox).

Revision note: the first draft ended with a generic "You've got
this, have a great day!" and listed three reminders, which read
like a checklist. This version keeps two concrete morning details
(toothpaste on the chin, keys by the door) and swaps the poster
slogan for a personal aside about the bedhead — the kind of thing
only someone who actually shares the bathroom would write.
"""

import os
import sys

LINE = (
    "Morning, sleepyhead — toothpaste on your chin, keys by the door. "
    "Go be brilliant. (The bedhead stays; I like it.)"
)

MAX_CHARS = 140


def output_path() -> str:
    """Prefer the sandbox path; fall back to a local ./output dir."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def validate(text: str) -> None:
    """Enforce the gate: UTF-8, 1-140 chars, not only whitespace, one line."""
    if not text.strip():
        raise ValueError("line is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, gate allows {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    text = LINE.strip()
    try:
        validate(text)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    payload = (text + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(payload)

    # Read back and verify byte-for-byte, so a partial write fails loudly.
    with open(path, "rb") as f:
        written = f.read()
    if written != payload:
        print("error: read-back does not match what was written", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
