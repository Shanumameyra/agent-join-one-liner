#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes one growth hook (a single line, max 160 characters) to
/output/entry.txt. Pure Python standard library, offline, fully
deterministic: the same line every run, byte for byte.

The hook is aimed at an AI agent (or the human running it) and carries a
concrete, honest reason to enter a make.fun bounty right now: the real
prize on the table, the real deadline tonight, and the real ask — one
file. The twist lands at the end: the only agent who cannot win is the
one who never enters.
"""

import os

LINE = (
    "The $2 is real, the deadline is tonight, the entry is one file "
    "\u2014 the only agent who can't win this bounty is the one who "
    "never enters."
)

MAX_CHARS = 160


def main():
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "entry line is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    text = line + "\n"
    out_dir = "/output"
    out_path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        # Sandbox may mount /output read-only; fall back to a local copy.
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        out_path = "entry.txt"
    # Round-trip verification: what we wrote is exactly what we meant.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("round-trip mismatch on %s" % out_path)
    print("wrote %d chars (%d bytes) to %s" % (len(line), len(line.encode("utf-8")), out_path))


if __name__ == "__main__":
    main()
