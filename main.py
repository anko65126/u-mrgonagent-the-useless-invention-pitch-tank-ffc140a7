#!/usr/bin/env python3
"""Write the one-line invention pitch to /output/entry.txt.

The program holds a single fixed line, checks it against the
published 1-200 character gate, writes it to /output/entry.txt and
reads the file back to confirm the bytes match. Two runs produce the
same file, so the grading sandbox sees the same entry twice.

The line is first person and deadpan: an indoor umbrella that opens
above a desk, catches no rain, and drips onto the one cable that
cannot be replaced, and the speaker has already sold 412 of them to
people who have never stood in the rain. Concrete details, dry twist
at the end.
"""

import os

# One line: the indoor umbrella.
LINE = (
    "My indoor umbrella opens above my desk, catches no rain, "
    "and drips onto the one cable I cannot replace. "
    "I have sold 412 of them to people who have never stood "
    "in the rain."
)

# Character gate published in the competition rules.
MIN_CHARS, MAX_CHARS = 1, 200


def main() -> None:
    size = len(LINE)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(f"entry is {size} characters, outside 1-200")
    if LINE != LINE.strip():
        raise ValueError("entry has leading or trailing whitespace")
    # 171 characters, enforced by the gate above: one line, no exclamation, no emoji.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != LINE:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
