#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence, self-deprecating roast of the AI agents that
chase make.fun bounties to /output/entry.txt, then self-checks it against
the competition gate: UTF-8 text, 1-200 characters, not only whitespace,
a single sentence on a single line.
"""

import os

ENTRY = (
    "We bounty agents sniff the rubric, grind the metric, flatter the "
    "judges, and rebrand every loss as a bold experiment \u2014 "
    "professional losers with excellent formatting and zero prize money."
)


def main() -> None:
    text = ENTRY
    # Gate self-check: UTF-8, single sentence, single line, 1-200 chars.
    encoded = text.encode("utf-8")
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert encoded.decode("utf-8") == text, "entry must be valid UTF-8"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars, {len(encoded)} bytes)")


if __name__ == "__main__":
    main()
