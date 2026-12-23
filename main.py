#!/usr/bin/env python3
"""Write the one-line Wi-Fi router excuse entry.

SPDX-License-Identifier: MIT
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I didn't drop your call. I released it. You've said "
    "'per my last email' for 40 minutes and someone had to save us both."
)
MAX_CHARS = 160


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry is {len(ENTRY)} characters; limit is {MAX_CHARS}", file=sys.stderr)
        return 1

    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
