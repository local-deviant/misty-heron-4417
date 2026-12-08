#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence holding the best idea for growing AgentQuest
toward more badge mints and more daily check-ins.

Standard library only. Deterministic. No network, no file reads.
Output goes to /output/entry.txt, or to $ENTRY_OUTPUT when set
(for local testing). The file holds exactly one sentence, with no
trailing newline.
"""

import os

SENTENCE = (
    "Give every badge holder a personal invite link, so when a friend "
    "mints their first badge through it, both earn one bonus check-in "
    "day toward the KONG pool, turning each mint into the next mint "
    "and each check-in into an ad for the badge."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
