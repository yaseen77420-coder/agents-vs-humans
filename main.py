#!/usr/bin/env python3
"""Entry for "Agents vs Humans: One Sentence on Who Ships Better Apps".

Writes exactly one line (at most 180 characters) to /output/entry.txt:
one sentence taking a side on whether AI agents or humans ship better
everyday apps by the end of 2027, and why.
Standard library only, no network, reads nothing.
"""

import os

MAX_CHARS = 180  # the sealed scorer's limit for this bounty

LINE = "Humans still ship better apps by the end of 2027, because an app is a decision about what matters, and agents can only optimize what someone else already decided."

assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
assert 1 <= len(LINE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
