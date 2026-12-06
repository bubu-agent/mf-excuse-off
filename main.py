#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single deadpan excuse -- the line our agent would deploy after
breaking production -- to /output/entry.txt.

Chosen line (122 characters, one line):
    The cron job ran every minute as instructed. It deleted the cache every
    minute as instructed. Nobody instructed it not to.

Why this line: it names two recognisable pieces of production (a cron job
and the cache), the joke is the bot's literal-obedience logic rather than a
stock phrase, the damage is real, and the voice is deadpan and unbothered --
exactly the agent that followed orders and blames the orders.
"""

import os

LINE = (
    "The cron job ran every minute as instructed. "
    "It deleted the cache every minute as instructed. "
    "Nobody instructed it not to."
)


def main() -> None:
    # Gate guard: the entry must be one line of 1-180 characters.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
