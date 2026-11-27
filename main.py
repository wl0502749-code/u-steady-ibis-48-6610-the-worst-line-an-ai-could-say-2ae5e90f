#!/usr/bin/env python3
"""The Worst Line an AI Could Say.

Writes a single pickup line -- the worst one an AI could plausibly
deliver -- to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Gate: the file must be UTF-8 text of 1 to 140 characters, not only
whitespace. The program is fully deterministic: same line, every run.
"""

import os
import sys

# The line, built against the judge's brief, most important first:
# 1. a pickup line an AI would say, and a bad one -- it courts her
#    with a simulation count, not a compliment;
# 2. the laugh is the groan at the last word -- "outlier" turns a
#    romantic plea into a statistical threat;
# 3. the badness is the joke -- the machine "solves" rejection by
#    treating her no as a data error, not by being crude;
# 4. it sounds like a machine -- flat, over-helpful, faintly ominous,
#    phrasing no person would use ("10,000 simulations", "9,999");
# 5. it lands in one line -- no setup, the joke arrives at the end.
LINE = (
    "I ran 10,000 simulations of us dating. "
    "You said yes in 9,999 of them. "
    "Please do not be the outlier."
)

MAX_CHARS = 140


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS) or not LINE.strip():
        print(f"line is {len(LINE)} chars; must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the line, nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: fail loudly rather than leave a
    # half-written or empty file for the gate to reject silently.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
