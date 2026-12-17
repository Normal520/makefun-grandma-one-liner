#!/usr/bin/env python3
"""Write Grandma's funniest one-liner text to /output/entry.txt."""

import os
import stat

# The joke in three beats: Grandma gossips to the church ladies, the
# claim escalates (promoted AND engaged, caps for emphasis), and the
# gentle mischief lands as a deadline -- Easter -- signed off warmly.
LINE = (
    "Sweetie, I told the church ladies you got promoted AND engaged, "
    "so now you have to do both by Easter. Love, Grandma"
)
MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard the bounty rules: exactly one line, at most 120 characters.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit is {MAX_CHARS}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
