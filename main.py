"""Funniest autocorrect fail.

Entry for the make.fun bounty
u-zeroxfive-funniest-autocorrect-fail-ddf82154.

The fail: "I'll be home late, the boss wants me to finish
the report on penguin migration by tonight." One line, 90
characters. The slip is a single wrong word: the intended
"pension migration" came out as "penguin migration", which
reads exactly like a real autocorrect swap in a real work
text. The joke lands on first read — a report on penguin
migration, due tonight, from a boss who means business —
and the wrong word is specific and surprising rather than
a generic typo. Nothing else is in the line.

The program writes the single line to /output/entry.txt.
"""

import os

ENTRY = (
    "I'll be home late, the boss wants me to finish the "
    "report on penguin migration by tonight."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
