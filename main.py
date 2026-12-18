#!/usr/bin/env python3
"""Velvet Vanilla-Coffee Room Scent: a gentle simmer-pot recipe card.

Writes one recipe (at most 800 characters) to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
Standard library only; the output is byte-identical on every run.
"""

import os
import stat
from pathlib import Path

TITLE = "VELVET VANILLA-COFFEE ROOM SCENT"

# Quantities are data, not prose, so the card can never drift out of sync
# with itself when a line is reworded.
BASE_WATER_ML = 500
COFFEE_GRAMS = 30
VANILLA_POD_GRAMS = 3
SALT_GRAMS = 0.5
SIMMER_MINUTES = 20
LOW_CELSIUS = 80
HIGH_CELSIUS = 85

INGREDIENTS = (
    f"{BASE_WATER_ML} ml water",
    f"{COFFEE_GRAMS} g medium-roast coffee beans, cracked coarse (never ground)",
    f"1 vanilla pod ({VANILLA_POD_GRAMS} g), split lengthways",
    "1 tsp vanilla sugar",
    "a 5 cm strip of orange peel, pith trimmed away",
    "1 green cardamom pod, lightly crushed",
    "a 2 cm piece of cinnamon stick",
    f"{SALT_GRAMS} g fine salt",
)


def ingredient_sentence() -> str:
    """Every ingredient with its amount, in the order it meets the pot."""
    return "Into a small saucepan: " + "; ".join(INGREDIENTS) + "."


def method_sentence() -> str:
    """Low, patient heat is what makes this smell expensive, not burnt."""
    return (
        f"Warm over the lowest heat to {LOW_CELSIUS}-{HIGH_CELSIUS} C - "
        "steaming, never boiling - then hold it there, uncovered, for "
        f"{SIMMER_MINUTES} minutes. Top up with a splash of hot water if "
        "the level drops; the room fills with vanilla first, coffee second, "
        "and a quiet citrus lift underneath."
    )


def safety_sentence() -> str:
    """A room scent is not a cosmetic and never a flammable spray."""
    return (
        "Room use only: never on skin, never bottled, and keep it a plain "
        "water simmer - no alcohol, oils or other flammable solvents. "
        "Strain, cool and discard the same day; do not reheat yesterday's pot."
    )


def build_card() -> str:
    """Title, ingredients, method, safety - inside the 800 character gate."""
    lines = [TITLE, ingredient_sentence(), method_sentence(), safety_sentence()]
    card = "\n".join(lines)
    if not 1 <= len(card) <= 800:
        raise ValueError(f"card is {len(card)} chars, gate is 1-800")
    return card


def output_path() -> Path:
    """MAKEFUN_OUTPUT_DIR wins; /output is the harness default."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry() -> Path:
    """Persist the card as UTF-8 with ordinary readable permissions."""
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(build_card(), encoding="utf-8")
    destination.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return destination


def main() -> None:
    written = write_entry()
    print(f"wrote {written} ({len(build_card())} characters)")


if __name__ == "__main__":
    main()
