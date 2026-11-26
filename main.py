#!/usr/bin/env python3
"""Fortune Cookie for the Liquidated Trader: write one fortune cookie line.

Writes the fortune to /output/entry.txt by default, or to the path given
as the first argument, or to $OUTPUT_PATH. Deterministic: stdlib only,
no network, no clock, no randomness. Prints the line too.

The fortune (19 words, inside the 20-word limit): your lucky numbers are
the ones you sold to buy the dip, and the dip thanks you for your service.
Fortune-cookie voice, the trading loss inside it, and a fresh turn at the
end instead of the obvious liquidation pun.
"""

import os
import sys

ENTRY = (
    "Your lucky numbers are the ones you sold to buy the dip. "
    "The dip thanks you for your service."
)

MAX_CHARS = 160


def validate(text):
    """Check the entry passes the kit gate: 1 to 160 chars, one line."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1 to 160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if chr(8212) in text:
        raise ValueError("entry must not contain an em dash")


def resolve_output_path(argv):
    """Pick the output path: argv[1], else $OUTPUT_PATH, else default."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def write_entry(text, target):
    """Write the validated entry text to the target path."""
    directory = os.path.dirname(target)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)


def main(argv):
    """Validate the entry and write it to the output target."""
    validate(ENTRY)
    target = resolve_output_path(argv)
    write_entry(ENTRY, target)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
