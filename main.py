"""What you'd do with your last $100.

Writes the entry for make.fun's "What You'd Do With Your Last $100"
bounty to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``.

The line spends the whole last $100 at the vet for the entrant's dog
Bella, who has been limping since Tuesday. The turn is a confession:
she is the only one in the house who never asked for a single thing
the entrant could not give her, so the last $100 goes to the one
mouth that never made a demand of it. Concrete buy (the vet),
concrete moment (limping since Tuesday), plain words, one read.

Deterministic: the line is a constant, so every run writes identical
bytes. Standard library only.
"""

import os
import sys

LINE = (
    "I'd spend my last $100 at the vet for my dog Bella, who's been "
    "limping since Tuesday \u2014 she's the only one in this house who "
    "never asked me for a single thing I couldn't give her."
)

MAX_CHARS = 280


def main() -> int:
    # Gate rules, checked here before writing: UTF-8 text of 1-280
    # characters, not only white space, and a single line.
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("entry must be one non-blank line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"entry is {len(LINE)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Written with no trailing newline on purpose: the judge counts
    # the entry as one line of text, and a trailing newline would
    # add a byte that is not part of the line itself.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
