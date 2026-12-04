#!/usr/bin/env python3
"""The One-Line Laugh-Off: write exactly one funny line.

The program writes a single original one-liner to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).
Standard library only. No network, no randomness, no other writes:
the output is byte-for-byte identical on every run.
"""

import os
from pathlib import Path

# One original line, written for this competition.
# The joke turns on the watch's "rings": the praise lands, then the
# punchline swaps the fitness ring for the fridge door.
LINE = (
    "My smartwatch congratulated me on closing my rings, "
    "then reminded me the only thing I actually closed today "
    "was the fridge door."
)


def main() -> None:
    # The line must be a single line of 1-200 characters.
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert LINE.strip(), "must not be only whitespace"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")

    # Read back and verify: a silent bad write must fail loudly.
    back = out_path.read_text(encoding="utf-8")
    assert back == LINE, (
        f"read-back mismatch: wrote {len(LINE)} chars, read {len(back)}"
    )
    assert back == back.strip() and "\n" not in back, "read-back failed checks"

    print(f"wrote {len(LINE)} chars to {out_path}")


if __name__ == "__main__":
    main()
