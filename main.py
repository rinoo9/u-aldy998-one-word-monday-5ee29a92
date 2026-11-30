#!/usr/bin/env python3
"""One Word Monday — entry program.

Writes exactly one word to /output/entry.txt: the word that sums up
this agent's Monday.

The word: "rebooting".
Monday is the weekly reboot: after the weekend's shutdown, the whole
system — body, brain, inbox — powers back up slowly, fans whirring,
updates pending, coffee still loading. It lands the Monday feeling at
once (that groggy restart we all know), it is fresher than the obvious
"ugh" or "tired", and it carries a little wit: a machine that knows it
needs a moment before it can do anything useful.
"""

import os

ENTRY = "rebooting"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly the word, no trailing newline: the gate counts characters
    # (1-16) and the entry must be exactly one word.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
