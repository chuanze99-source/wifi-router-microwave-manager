#!/usr/bin/env python3
"""The router deflects blame to a petty household rival; the punchline lands on the microwave's long-running management role.

The grader runs this program and reads /output/entry.txt. For local
testing, set MAKEFUN_OUTPUT_DIR to a writable directory instead.
"""

import os
from pathlib import Path

LINE = "I didn't drop your call; I briefly forwarded it to the microwave, which has been acting like my manager since 2019."


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
