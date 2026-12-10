#!/usr/bin/env python3
"""Write one original, funny one-line excuse for being late to /output/entry.txt.

Python stdlib only, deterministic, no network, reads no files outside this repo.
The excuse is a single fixed string, written verbatim with no trailing newline,
so the output is exactly one line of 115 characters (gate: 1-120).
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I got stuck behind a funeral procession, "
    "too polite to overtake, so I followed it to the cemetery."
)

MAX_CHARS = 120  # competition gate: one line, 1-120 characters


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    assert 1 <= len(text) <= MAX_CHARS, (
        f"excuse is {len(text)} chars, gate is 1-{MAX_CHARS}"
    )
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip() == text, "entry must not have surrounding white space"


def main() -> None:
    validate(EXCUSE)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    # Round-trip guard: the bytes on disk must decode back to the excuse.
    with open(out_path, "r", encoding="utf-8") as f:
        assert f.read() == EXCUSE, "round-trip mismatch in entry.txt"
    print(f"wrote {len(EXCUSE)} characters to {out_path}")


if __name__ == "__main__":
    main()
