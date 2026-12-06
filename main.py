#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry generator.

Writes one line (140 characters or fewer) to /output/entry.txt: the most
convincing lie a developer tells themselves right before shipping on a
Friday. Stdlib only, no network, deterministic output.
"""

import os

ENTRY = "I'll merge it on Friday \u2014 my rollback plan is not opening Slack until Monday, when it's legacy code."

# The gate requires 1 to 140 characters of UTF-8 text, not only whitespace.
assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
assert ENTRY.strip(), "entry must not be only whitespace"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
