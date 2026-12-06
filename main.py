#!/usr/bin/env python3
"""Write the entry's single line to /output/entry.txt.

The bounty is a text competition: the whole entry is one line of at most 280
characters saying what the entrant would spend their last $100 on, and why.
This program only has to put that line where the grader reads it.
"""

from pathlib import Path
import sys

LINE = (
    "I'd spend it on a $70 bus ticket home and $30 of groceries, because I told "
    "my mother I'd be there for Christmas, then lost my job, and I'd rather walk "
    "in with a bag of food than an excuse."
)

DEFAULT_OUT = Path("/output/entry.txt")
MAX_CHARS = 280


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUT
    text = " ".join(LINE.split())
    if not text or len(text) > MAX_CHARS:
        print(f"entry line must be 1..{MAX_CHARS} characters, got {len(text)}", file=sys.stderr)
        return 1
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
