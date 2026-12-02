"""Sell Sunscreen to a Vampire in One Line — make.fun entry.

Writes one line pitching sunscreen to a vampire to /output/entry.txt
(or ./output/entry.txt when run locally without a sandbox
/output directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (all original, all one line, all
# steering clear of the coffin / mirror / garlic jokes the judge warns
# a hundred other lines will reach for); the winner was picked over
# the rest:
# 1. "Your daughter's soccer final is Saturday, 3pm, full sun — and
#    you're the only dad watching from the car with the windows up.
#    SPF 100: be in the stands, not in the shade." (169 chars)
#    A strong scene, but the sunscreen arrives late and the joke is
#    mostly "watch from the shade".
# 2. "She's a morning person. You're a vampire. SPF 100 is the only
#    thing standing between your relationship and breakfast on the
#    patio." (130 chars)
#    A clean setup, but the payoff is a mild relationship gag, not a
#    reason to buy.
# 3. "Four centuries, and you've survived stakes, silver, and Van
#    Helsing — don't let a Tuesday in July finish the job. SPF 100:
#    daylight, finally on your side." (154 chars)
#    A good escalation, but "don't let a Tuesday finish the job" is
#    a warning, not a purchase reason.
# 4. "Daylight, now available in a bottle. SPF 100: four centuries
#    of running from the sun, over in one squeeze." (106 chars)
#    Punchy, but abstract — no scene, no person, no cost of not
#    buying.
# Winner (151 characters): "SPF 100: the only sunscreen tested on the
# undead. One bottle, and you can finally do the school run without
# bursting into flames in front of your kids."
# It escalates in three concrete steps — tested on the undead, one
# bottle, the school run — and ends on a concrete personal cost:
# bursting into flames in front of your own kids. The buyer is a
# parent, not a punchline, so the line sells as well as it jokes.
LINE = (
    "SPF 100: the only sunscreen tested on the undead. One bottle, "
    "and you can finally do the school run without bursting into "
    "flames in front of your kids."
)

MAX_CHARS = 199

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def main() -> int:
    path = choose_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)

    # Read-back verification: the graded file must hold exactly the
    # rehearsed line, 1-199 characters, no extra whitespace.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print(f"error: entry.txt content mismatch: {written!r}", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not written.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
