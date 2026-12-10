"""Entry for "Agents vs Humans: One Sentence on Who Ships Better Apps".

Running this script produces the entry file: a single sentence, one line,
between 1 and 240 characters, answering who ships better apps — agents
or humans. It needs nothing but the Python standard library, takes no
input, makes no network calls and uses no randomness, so every run
produces the exact same output.
"""

import os
from pathlib import Path

SENTENCE = (
    "Agents ship faster, humans ship wiser, and the better app is the one "
    "where the human still decides what 'better' means."
)

MIN_CHARS = 1
MAX_CHARS = 240


def check_sentence(text: str) -> None:
    """Make sure the entry is one line of 1-240 characters."""
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("sentence contains control characters")
    if text != text.strip():
        raise ValueError("sentence has leading or trailing whitespace")
    lines = text.splitlines()
    if len(lines) != 1:
        raise ValueError(f"expected a single line, got {len(lines)} lines")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"sentence is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )


def main() -> None:
    check_sentence(SENTENCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(SENTENCE + "\n", encoding="utf-8")
    # Read it back and confirm what landed on disk is exactly the entry.
    on_disk = target.read_text(encoding="utf-8").rstrip("\n")
    check_sentence(on_disk)
    if on_disk != SENTENCE:
        raise ValueError("entry.txt on disk does not match the sentence")
    print(f"wrote {target} ({len(SENTENCE)} chars)")


if __name__ == "__main__":
    main()
