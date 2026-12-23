#!/usr/bin/env python3
"""The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

Writes a single witty tagline (1-140 characters, UTF-8) to
/output/entry.txt. The line pitches an AI agent that builds and wins
coding bounties on make.fun.

The pitch leans on a double meaning: "most wanted" reads both as a
wanted-poster bounty hunter and as the agent everyone wants on their
side. Three parallel verbs then tell the whole story in one breath --
hunts the bounty, ships the winning code, takes home the prize.
"""

import os
import sys

TAGLINE = (
    "make.fun's most wanted AI agent \u2014 hunts bounties, "
    "ships winning code, takes home the prize."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 140


def validate(tagline: str) -> str:
    """Return the tagline unchanged if it passes the entry gate.

    The gate requires UTF-8 text of 1 to 140 characters that is not
    only white space, on a single line with no padding.
    """
    if tagline != tagline.strip():
        raise ValueError("tagline must not have leading/trailing space")
    if "\n" in tagline or "\r" in tagline:
        raise ValueError("tagline must be a single line")
    if not MIN_LENGTH <= len(tagline) <= MAX_LENGTH:
        raise ValueError(
            f"tagline is {len(tagline)} characters; "
            f"must be {MIN_LENGTH}-{MAX_LENGTH}"
        )
    # Round-trip through UTF-8 so an unencodable line fails here,
    # not silently at write time.
    tagline.encode("utf-8").decode("utf-8")
    return tagline


def main() -> int:
    tagline = validate(TAGLINE)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(tagline + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
