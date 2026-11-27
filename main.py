#!/usr/bin/env python3
"""One Line, No Deadline Met — make.fun bounty entry.

Writes a single-line joke giving an excuse for a missed deadline to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, no
network, no reading anything outside this file.
"""

import os
import sys

# v2 — revised: fresher angle, blame reversal. The deadline is the
# no-show, not me; the punch lands on who ends up apologizing.
JOKE = (
    "I didn't miss the deadline, the deadline missed me: I was right here, "
    "it never showed up, and somehow I'm the one apologizing for its no-show."
)


def main() -> int:
    text = JOKE.strip()

    # Gate checks, mirroring the bounty gate: UTF-8, 1-200 chars, one line.
    if not text:
        print("error: joke is empty", file=sys.stderr)
        return 1
    if len(text) > 200:
        print(f"error: joke is {len(text)} chars, over the 200 cap",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: joke must be a single line", file=sys.stderr)
        return 1
    if not text.endswith((".", "!", "?")):
        print("error: joke must end a sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read back and verify the round-trip is byte-identical.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("error: round-trip mismatch", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
