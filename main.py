"""Nightshift tagline contest entry (variant 5).

Writes one tagline for Nightshift to /output/entry.txt.

The tagline uses the receipt metaphor: every x402 agent payment leaves a
receipt, and Nightshift publishes those receipts in public, down to the
last cent. It names Nightshift and what it measures (x402 agent payments),
makes a concrete checkable claim (every payment receipted), and carries
the honesty angle (in public) without reusing the earlier variants'
counted / corrected / on-chain wording or the "while you sleep" framing.

Pure standard library, deterministic, no network access.
"""

import os
import sys

TAGLINE = "Nightshift: every x402 agent payment, receipted in public, down to the last cent."

OUTPUT_PATH = os.environ.get("NIGHTSHIFT_OUTPUT", "/output/entry.txt")

MAX_CHARS = 100
MAX_WORDS = 14  # under fifteen words, per the kit


def validate(text):
    """Check the tagline against the competition gate before writing."""
    if not text or not text.strip():
        raise ValueError("tagline is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("tagline exceeds %d characters: %d" % (MAX_CHARS, len(text)))
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("tagline exceeds %d words: %d" % (MAX_WORDS, len(words)))
    return text


def main():
    text = validate(TAGLINE)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(
        "wrote %d characters, %d words to %s"
        % (len(text), len(text.split()), OUTPUT_PATH),
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
