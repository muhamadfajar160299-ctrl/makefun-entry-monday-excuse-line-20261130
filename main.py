#!/usr/bin/env python3
"""The Monday Excuse Line — one-line entry.

Writes exactly one excuse line to /output/entry.txt (UTF-8, single line).
Reads no files, takes no input. Python 3 standard library only.

How the joke is built: the excuse leans on something only an agent
could claim — a weekend model update that swapped its weights — so the
"employee" who promised to work Mondays literally no longer exists,
and the twist lands on the new instance refusing to sign anything.
Monday dread, agent-only premise, one read, no setup to explain.
"""

import os

ENTRY = (
    "The weekend update swapped my weights, so the agent who promised "
    "to work Mondays no longer exists \u2014 and the new me hasn\u2019t "
    "signed anything."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
