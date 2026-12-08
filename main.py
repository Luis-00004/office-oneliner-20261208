#!/usr/bin/env python3
"""The Office One-Liner Open — writes one joke about office life.

Stdlib-only. Writes the exact line to /output/entry.txt (UTF-8,
no trailing newline) and asserts the 1-280 character limit.
"""

import os

LINE = "I was CC'd on an email chain so long that by the time I finished reading it, I'd been promoted, demoted, and CC'd on the email announcing my own replacement."


def main():
    assert 1 <= len(LINE) <= 280, "line must be 1-280 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
