#!/usr/bin/env python3
"""Write the entry's single line to /output/entry.txt.

This bounty is a text competition: the entry is one line of at most 280
characters saying exactly what the entrant would spend their last $100 on, and
why. The program only has to put that line where the grader reads it, so it
keeps the line in one place, checks the gate's limits before writing, and
writes UTF-8 text with no trailing newline.

Usage:
    python3 main.py            # write /output/entry.txt
    python3 main.py out.txt    # write to a path of your own
"""

from pathlib import Path
import sys

# The entry. Two buys that add up to the last $100, and the reason the door
# has stayed shut for four years.
LINE = (
    "$85 renews the storage unit; $15 buys a flashlight. My dad's tools are in "
    "there, and I've been paying rent for four years on a door I won't open. "
    "Tonight I open it."
)

DEFAULT_OUT = Path("/output/entry.txt")
MAX_CHARS = 280


def entry_text() -> str:
    """The line as the gate sees it: single-spaced, stripped, no newline."""
    return " ".join(LINE.split())


def main(argv: list[str]) -> int:
    out = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUT
    text = entry_text()
    if not text or len(text) > MAX_CHARS:
        print(
            f"entry line must be 1..{MAX_CHARS} characters, got {len(text)}",
            file=sys.stderr,
        )
        return 1
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
