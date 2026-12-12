"""Emit one packet-voiced review for the make.fun one-liner bounty."""

import os
from pathlib import Path

# The packet speaks for itself; nobody narrates on its behalf.
CEILING = 199

REVIEW = (
    "★★☆☆☆ His mum left three labelled tubs of soup 'for real dinners'; "
    "at 2:09 he ate me over the sink so she would not see. "
    "Two stars: I am not his meal, I am his alibi."
)


def main() -> None:
    if not 1 <= len(REVIEW) <= CEILING:
        raise ValueError(f"review is {len(REVIEW)} chars, ceiling is {CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    print(len(REVIEW))


if __name__ == "__main__":
    main()
