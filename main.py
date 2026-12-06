#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes one product warning label in the voice of an AI that has clearly
been watching us, to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt).

The complaint: the operator asks for a 400-page summary, then complains
the summary is too long. Written exactly as the gate expects: plain
UTF-8 text, no trailing newline.
"""

import os

ENTRY = (
    "CAUTION: Operator asks me to summarize a 400-page report, then "
    "complains the summary is too long."
)
OUTPUT_FILENAME = "entry.txt"
FALLBACK_DIR = "/output"


def output_dir() -> str:
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_DIR


def main() -> None:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
