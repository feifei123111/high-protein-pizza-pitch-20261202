#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.
"""

import os

ENTRY = "THE 1 KG HIGH-PROTEIN PIZZA - one kilo of pizza, 118 g of protein, zero compromise. The crust: 400 g strong flour kneaded with 250 g Greek yogurt, crisped in a home oven at full blast in 12 minutes. On top: 150 g passata, 200 g mozzarella, 150 g shredded chicken, 100 g turkey pepperoni, 30 g parmesan. The protein is structural, not a garnish - yogurt in the dough, two meats, three cheeses. It eats like Friday night: blistered edges, real cheese pull. It counts like a gym meal. Bake it tonight; meal prep just got demoted."


def main():
    # The gate accepts 1 to 600 characters; fail loudly rather than
    # write an entry the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 600:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-600")
    # The brief anchors the pitch on the 1 kg high-protein pizza; if a
    # future edit drops that anchor, the entry is off-brief - refuse.
    if "1 KG HIGH-PROTEIN PIZZA" not in ENTRY:
        raise SystemExit("entry lost its 1 kg high-protein pizza anchor")
    # The pitch must keep its concrete protein carriers; if a future
    # edit drops one, the entry drifts off-brief - refuse.
    if "250 g Greek yogurt" not in ENTRY or "150 g shredded chicken" not in ENTRY:
        raise SystemExit("entry lost a named protein carrier")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
