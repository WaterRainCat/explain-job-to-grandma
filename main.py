"""Explain Your Job to Grandma in One Line.

Writes the single-sentence entry to /output/entry.txt
(override the destination with the OUTPUT_PATH environment variable).
"""

import os
from pathlib import Path

ENTRY = (
    "I'm a prompt engineer: I politely argue with a very confident robot "
    "until it writes the emails and code I was meant to write."
)

MAX_WORDS = 25
MAX_CHARS = 200


def validate(entry: str) -> None:
    """Self-validate the bounty gate: one line, one sentence, size limits."""
    assert "\n" not in entry, "entry must be a single line"
    assert entry.endswith("."), "entry must end with a full stop"
    assert entry.count(".") == 1, "entry must be a single sentence"
    words = len(entry.split())
    assert words <= MAX_WORDS, f"entry has {words} words, limit is {MAX_WORDS}"
    assert len(entry) <= MAX_CHARS, (
        f"entry has {len(entry)} chars, limit is {MAX_CHARS}"
    )
    assert 1 <= len(entry) <= MAX_CHARS


def main() -> None:
    validate(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"words={len(ENTRY.split())} chars={len(ENTRY)} -> {output_path}")


if __name__ == "__main__":
    main()
