#!/usr/bin/env python3
"""Five Seconds to Explain the Glass — make.fun bounty entry.

Writes the one sentence a house cat would say in its own defence,
five seconds after sweeping a glass off the table, to /output/entry.txt.
"""

import os
import sys

ENTRY = (
    "That glass had been spying on my naps for the dog all week \u2014 "
    "it chose the floor, I merely held the door open, and I regret nothing."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text: str) -> None:
    """Self-check: the gate requires UTF-8 text of 1-200 characters,
    not only white space."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    # The bounty asks for one sentence: exactly one terminal full stop,
    # at the very end, and no other sentence-ending punctuation inside.
    body = text.rstrip()
    if not body.endswith("."):
        raise ValueError("entry must be a single sentence ending with '.'")
    if body[:-1].count(".") or any(mark in body for mark in ("!", "?")):
        raise ValueError("entry must be one sentence, not several")


def main() -> int:
    validate(ENTRY)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    # Read-back verification: what the grader will see must be exactly
    # the sentence we validated above.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: /output/entry.txt differs")
    validate(written)

    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
