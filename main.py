"""One-line entry: the funniest excuse for being late to work.

The program writes a single line (at most 160 characters)
to /output/entry.txt, as the competition gate requires.
"""

import os

LINE = (
    "ExcuseLab turns 'sorry I'm late' into a polished alibi in one tap: "
    "today my alarm, maps and calendar apps conspired before coffee."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
