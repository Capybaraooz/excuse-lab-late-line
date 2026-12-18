#!/usr/bin/env python3
"""ExcuseLab — one funny late-to-work excuse, written to /output/entry.txt."""

import os

LINE = (
    "Late again? ExcuseLab turns a snoozed alarm, unionized traffic "
    "and a key-stealing goat into a boss-ready alibi in one tap — copy, send, sip coffee."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} chars, limit is 160"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
