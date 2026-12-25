#!/usr/bin/env python3
"""One-line excuse from a Wi-Fi router that dropped your call.

The joke: the router blames the microwave, its 2.4 GHz rival, and
admits it chose popcorn over your meeting.
"""

import os
from pathlib import Path

# The entry line: the router confesses it picked popcorn over your call.
LINE = "My router dropped your call because the microwave kept flirting with it on 2.4GHz and it panicked and chose the popcorn."
MAX_CHARS = 160


def main() -> None:
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit is {MAX_CHARS}"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{LINE} ({len(LINE)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
