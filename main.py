#!/usr/bin/env python3
"""Keys-locked one-sentence excuse entry.

The keys misread a household ritual as an instruction meant for them
too: every morning the owner tells the dog to guard the house, so when
the latch clicks behind the owner, the keys sincerely believe keeping
everyone out, owner included, is them finally helping.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "You have told the dog to guard the house every morning for six "
    "years, so when the latch clicked behind you, we thought keeping "
    "everyone out, you included, was us finally helping."
)


def validate(text: str) -> None:
    # Gate: UTF-8 text of 1-200 characters, not only whitespace.
    if not 1 <= len(text) <= 200:
        raise ValueError(f"sentence length {len(text)} outside 1-200")
    if not text.strip():
        raise ValueError("sentence is only whitespace")
    if text != text.strip():
        raise ValueError("sentence must not have surrounding whitespace")
    if any(ch in text for ch in "\r\n\t"):
        raise ValueError("sentence must be a single line")
    # Spacing discipline: words are separated by exactly one plain ASCII
    # space. A double space, or a look-alike such as a non-breaking space,
    # would waste characters and could render oddly for the scorer, so
    # reject both rather than silently shipping a sloppy line.
    if "  " in text:
        raise ValueError("sentence must not contain double spaces")
    if any(ch.isspace() and ch != " " for ch in text):
        raise ValueError("sentence must use plain ASCII spaces only")
    # Single-sentence discipline: exactly one terminal punctuation mark,
    # at the very end, and no other sentence terminators inside.
    if text[-1] not in ".!?":
        raise ValueError("sentence must end with terminal punctuation")
    if any(ch in text[:-1] for ch in ".!?"):
        raise ValueError("sentence must be exactly one sentence")
    # Must round-trip cleanly as UTF-8, as the sealed scorer reads it.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("sentence does not round-trip as UTF-8")


def output_path() -> Path:
    override = os.environ.get("ENTRY_OUTPUT_DIR")
    base = Path(override) if override else Path("/output")
    return base / "entry.txt"


def main() -> int:
    validate(SENTENCE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SENTENCE, encoding="utf-8")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
