#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — entry program.

Writes a single-line, sub-160-character 1-star review of Planet Earth
to /output/entry.txt, exactly as the competition requires. No network,
no input files, no dependencies: the entry text lives in this file.
"""

import os

ENTRY = (
    "One star. Stunning views, zero customer service. "
    "I reported the climate forty years ago and nobody has replied."
)


def main() -> None:
    # Self-check the competition gate before writing anything:
    # 1-159 characters, a single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
