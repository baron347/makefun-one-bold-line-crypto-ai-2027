#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction to /output/entry.txt.
Deterministic: no randomness, no network, no time dependence.
"""

import os

ENTRY = (
    "By October 2027, an AI agent's on-chain loan is liquidated by a "
    "smart contract \u2014 the first machine bankruptcy, and no human is "
    "in the loop."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
