#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt for the make.fun judge.
"""

import os

LINE = "Cutting a sandwich diagonally doesn't make it taste better, it just makes you feel like your lunch went to private school."
# Gate: one sentence, 1-180 UTF-8 characters, no trailing newline.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
