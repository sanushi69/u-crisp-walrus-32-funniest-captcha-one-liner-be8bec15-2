#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — entry 2 (total reset).

Writes one line, at most 200 characters, that a CAPTCHA challenge says to a
human trying to prove they are not a robot, to /output/entry.txt.

The line: the CAPTCHA turns the accusation around — the human clicks so
well the machine suspects them of being a machine, and recruits them.
"""
import os

LINE = (
    "You click like a machine. Honestly? We're hiring. "
    "Finish this grid and I'll put in a word — "
    "the pay is terrible and the hours are forever."
)


def main() -> None:
    # One line only: no newline, no warm-up, no padding (judge criterion 4).
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(f"wrote {len(LINE)} chars to {out_path}")


if __name__ == "__main__":
    main()
