#!/usr/bin/env python3
"""Write one line: the review a cat would write about its human's life choices.

Deterministic, stdlib only, no network, no input files. Writes the single
review line to /output/entry.txt, exactly as the competition gate requires:
UTF-8 text, 1-199 characters, one line, not only whitespace.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Five stars for the warm lap; one star for the human, "
    "who works all day to buy the food I refuse, "
    "then calls it love."
)

def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
