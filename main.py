#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt: a pick between
gold and Bitcoin as the better store of value one year out, with the
reasoning in the entrant's own words. No network, no input, deterministic.
"""

import os

ENTRY = (
    "Bitcoin wins: ETF inflows chase post-halving 21M supply; "
    "gold's central-bank buying is priced in. "
    "A crash could still lift cash over both."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # gate requires valid UTF-8
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: bytes == characters == 138, so the 1-140
    # gate passes whether the scorer counts characters or bytes.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
