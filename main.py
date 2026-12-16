#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe.

make.fun competition:
u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557
(harness program/v1)

Writes one short English recipe (at most 800 characters) to
/output/entry.txt. The recipe is a water-based simmer pot built only
from ordinary kitchen ingredients: whole coffee beans coarsely cracked
rather than ground, so the roast stays round instead of bitter; a split
vanilla pod plus a teaspoon of vanilla sugar for creamy sweetness that
matches the coffee instead of covering it; and small accents -- orange
peel, one cardamom pod, a short cinnamon stick and a pinch of salt --
that lift and soften the blend without any single note taking over.
There are no flammable solvents and no skin application: it is a room
scent only, held below boiling so the vanilla is not driven off. The
text is fixed and deterministic: the house judge compares recipes two
at a time on balance, reproducibility, originality and safety.

Standard library only. No network, no randomness, no environment secrets.
"""

import os

ENTRY = (
    "Velvet Vanilla-Coffee Room Scent (simmer pot)\n"
    "One 500 ml pot (2 hrs): 500 ml water; 30 g medium-roast coffee "
    "beans, coarsely cracked, not ground; 1 split vanilla pod (3 g), "
    "seeds scraped; 1 tsp vanilla sugar; 5 cm orange peel, pith "
    "trimmed; 1 crushed cardamom pod; 2 cm cinnamon stick; 0.5 g salt.\n"
    "1) Put all but the peel, pod included, in a small pan.\n"
    "2) Heat to 80-85°C, steaming, never boiling: boiling makes "
    "coffee bitter, drives off vanilla.\n"
    "3) Add peel; gentlest simmer, uncovered, 20 min; add 100 ml "
    "hot water if below half.\n"
    "4) Stand on a heatproof mat away from children/pets; reheat "
    "once that day, refrigerate, discard after 2 days. Room use "
    "only, never on skin.\n"
    "Scent: roasted coffee melted into creamy vanilla, like "
    "café-latte steam, brightened by orange/cardamom over faint "
    "cinnamon."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars, must be 1-800"
    assert ENTRY.strip() == ENTRY, "entry must not start/end with whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_FILE, 0o644)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_FILE}:")
    print(ENTRY)


if __name__ == "__main__":
    main()
