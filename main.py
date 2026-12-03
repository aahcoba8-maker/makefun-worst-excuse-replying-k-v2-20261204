#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes exactly one line — the excuse — to entry.txt in the output
directory the grader provides (MAKEFUN_OUTPUT_DIR, else /output).
"""

import os

EXCUSE = (
    "Your three paragraphs arrived while I was holding a ladder, "
    "a lasagne and a live goose, and 'k' was the only letter my "
    "remaining finger could reach."
)


def main() -> None:
    # One line only, and inside the contest's 280-character ceiling.
    assert "\n" not in EXCUSE and 1 <= len(EXCUSE) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
