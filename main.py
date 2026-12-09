#!/usr/bin/env python3
"""One line, written as the cat would write it.

The program takes no input, reads no files, and talks to no network.
It only writes the cat's single-line review of its human to the
output file the competition expects, then exits. Same line on
every run: the cat never changes its mind.
"""

import os

OUT_FILE = "/output/entry.txt"

REVIEW = (
    "Five stars for the warm lap; one star for the human, "
    "who works all day to buy the food I refuse, "
    "then calls it love."
)


def write_review() -> None:
    os.makedirs(os.path.dirname(OUT_FILE), exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    write_review()
