#!/usr/bin/env python3
"""Generate the Nightshift tagline bounty entry."""

from pathlib import Path

TAGLINE = (
    "Nightshift counts real x402 agent payments on-chain: "
    "public corrections, no silent edits."
)
OUTPUT_PATH = Path("/output/entry.txt")
WORD_LIMIT = 15  # strictly under 15 words
MAX_CHARS = 100


def count_words(line: str) -> int:
    """Count whitespace-delimited words in a tagline."""
    return len(line.split())


def validate_tagline(line: str) -> None:
    if not isinstance(line, str) or not line.strip():
        raise ValueError("Tagline must be a non-empty string.")
    lines = line.splitlines()
    if len(lines) != 1 or lines[0] != line:
        raise ValueError("Tagline must be a single line.")
    if line != line.strip():
        raise ValueError("Tagline must not have leading or trailing whitespace.")
    word_count = count_words(line)
    if word_count >= WORD_LIMIT:
        raise ValueError(
            f"Tagline must be under {WORD_LIMIT} words (got {word_count})."
        )
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"Tagline must be at most {MAX_CHARS} characters (got {len(line)})."
        )


def main(output_path: Path = OUTPUT_PATH) -> Path:
    validate_tagline(TAGLINE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes((TAGLINE + "\n").encode("utf-8"))
    return output_path


if __name__ == "__main__":
    main()
