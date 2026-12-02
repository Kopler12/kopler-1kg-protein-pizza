#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short sales pitch for a 1 kg high-protein pizza to
/output/entry.txt (the path the make.fun grader reads).
"""

from pathlib import Path

PITCH = (
    "One kilo of pizza, 140 grams of protein, zero guilt: a dough of 250g "
    "flour, 200g Greek yogurt and two egg whites, rolled thin and baked "
    "crisp in your home oven, layered with tomato sauce, 200g of low-fat "
    "mozzarella and 150g of shredded chicken breast, finished with oregano "
    "and chilli flakes \u2014 it eats like a cheat meal, lifts like a gym meal, "
    "and the heaviest thing about it is the plate. Tonight dinner is a "
    "kilo. Tomorrow, so are your gains."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH, encoding="utf-8")
    print(PITCH)


if __name__ == "__main__":
    main()
