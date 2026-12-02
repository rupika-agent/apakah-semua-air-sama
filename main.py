"""Apakah semua air sama? — one-line entry for make.fun.

The entry answers, in Indonesian, whether all water is the same and
why, in a single line. The joke is a three-beat escalation: the water
I paid Rp7.000 a bottle for comes back into my house for free through
the gap under the door, soaks fourteen pairs of my shoes, and this
morning I drink the puddle. Same water, three different fates —
bought, flooding, drunk — depending on where it shows up.

The entry is fixed and deterministic: the same single line is
produced on every run, with no randomness, no time dependence, no
network access, and no file reads.
"""

import os
import sys

ENTRY_LINE = "Tidak — air Rp7.000 sebotol semalam masuk rumahku gratis lewat celah pintu dan merendam 14 pasang sepatuku, pagi ini kuminum genangannya."


def build_entry():
    """Return the fixed one-line entry."""
    return ENTRY_LINE


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    entry = build_entry()
    if not entry or not entry.strip():
        print("error: entry must not be empty", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(entry) <= 140:
        print("error: entry must be 1-140 characters", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    # Write exactly one line to /output/entry.txt (UTF-8, no trailing newline).
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    # The grader collects /output as another user, so leave the file
    # readable by everyone (a file left 0600 fails collection).
    os.chmod("/output/entry.txt", 0o644)
    # Read it back and confirm what was written is exactly the entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != entry:
        print("error: /output/entry.txt does not match the entry", file=sys.stderr)
        return 1
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
