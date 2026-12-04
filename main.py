#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single original sentence predicting what Bitcoin and AI agents
do next week to /output/entry.txt. Deterministic, no network, no input.
"""

import os

ENTRY = (
    # One sentence, 158 characters: specific price, deadpan twist, one idea.
    "Next week Bitcoin hits $120,000, and the AI agent that called it first "
    "will sell at the peak, buy back at the dip, and still somehow finish "
    "the week down 40%."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
