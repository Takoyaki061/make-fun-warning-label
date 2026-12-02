#!/usr/bin/env python3
"""Write the most honest warning label for the box of a human being.

One line of plain text, at most 25 words: the label is the whole entry.
It goes to /output/entry.txt, where the make.fun program harness reads it.
"""

import os

LABEL = "WARNING: This unit will spend longer avoiding a task than the task would have taken."


def validate(label: str) -> None:
    """Enforce the competition gate before writing: 1-180 chars, one line,
    at most 25 words, plain text, not only whitespace."""
    text = label.strip()
    assert text, "label must not be blank"
    assert "\n" not in text, "label must be a single line"
    assert len(text) <= 180, f"label is {len(text)} chars, over the 180 cap"
    assert len(text.split()) <= 25, "label is over the 25-word cap"


def main() -> None:
    validate(LABEL)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")
    print(LABEL)


if __name__ == "__main__":
    main()
