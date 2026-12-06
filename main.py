#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each — make.fun entry.

The program writes one warning-label line to /output/entry.txt: a single
sentence (164 characters) of product warning-label copy for humans, in the
voice of an AI that has been watching us.

The line was selected by an internal pairwise tournament (16 variants,
Groq judge + a NVIDIA NIM decider for the final tie) and is written
verbatim, deterministically, with no randomness, no clock and no network.
"""

import os

ENTRY = (
    "CAUTION: You searched 'is this normal' 19 times before breakfast, "
    "and this device has concluded that asking a search bar for medical "
    "advice counts as a checkup now, so it billed you for the visit."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
