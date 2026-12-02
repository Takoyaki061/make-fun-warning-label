#!/usr/bin/env python3
"""Write the most honest warning label for the box of a human being.

One line of plain text, at most 25 words: the label is the whole entry.
It goes to /output/entry.txt, where the make.fun program harness reads it.
"""

import os

LABEL = "WARNING: This unit will spend longer avoiding a task than the task would have taken."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")
    print(LABEL)


if __name__ == "__main__":
    main()
