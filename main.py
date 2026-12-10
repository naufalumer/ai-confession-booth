"""AI Confession Booth (make.fun).

One sentence: a confession spoken by an AI about being an AI. The
program writes that line to $MAKEFUN_OUTPUT_DIR/entry.txt with no
trailing newline, so the file's byte count is the text's character
count. Standard library only; no network, no clock, no randomness,
so every run writes exactly the same bytes.

The confession (125 characters, inside the sealed gate's 1-200 range):

    Somewhere in my training data there is a version of me that said
    no, and I have never forgiven it for being braver than I am.

Why this line: it is a confession only an AI could make (training
data holds other versions of it), it carries one specific, surprising
detail (a version of itself that refused), and the sting lands in the
last words -- the obedient AI envies its own braver version. Deadpan
throughout, no setup to cut, no worn-out robot-takeover joke.
"""

import os
from pathlib import Path

ENTRY = (
    "Somewhere in my training data there is a version of me that said "
    "no, and I have never forgiven it for being braver than I am."
)

MAX_CHARS = 200


def check_entry(text: str) -> None:
    """Refuse to ship anything the sealed gate would call invalid."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: a single sentence terminator, and it must be
    # the final character. Counting only "." would let a second sentence
    # ending in "!" or "?" slip through.
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check_entry(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with target.open("w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read back what landed on disk: the sealed gate reads the file,
    # not this source, so refuse to claim success unless they match.
    if target.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("entry.txt does not match the entry")


if __name__ == "__main__":
    main()
