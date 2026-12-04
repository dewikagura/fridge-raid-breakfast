"""Fridge Raid Breakfast -- oat-and-egg fritter recipe writer.

Writes one complete recipe entry (catchy name, ingredients with
amounts, numbered steps in order, protein per serving) to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

ENTRY = """Cheesy Oat-and-Egg Fritter: A 10-Minute Fridge-Raid Breakfast

Oats and eggs bake into one golden fritter: crisp outside, soft inside, frozen veg and melted cheese in the middle. One pan, ten minutes, full until class ends.

Ingredients (1 serving):
- 40 g instant oats (about 4 tbsp)
- 2 eggs
- 50 g mixed frozen veg
- 30 g grated cheddar
- 1 tbsp cooking oil
- 1/2 tsp salt, 1/4 tsp black pepper, 1/4 tsp paprika

Method:
1. Beat the eggs with the salt, pepper, and paprika. Stir in the oats and rest 2 minutes until the oats soak it up.
2. Heat the oil in a pan over medium heat.
3. Add the frozen veg and fry 1 minute until the water evaporates.
4. Pour in the batter, spread flat, scatter the cheese on top.
5. Cook 3 minutes until the base is golden and the edges set.
6. Flip it with the help of a plate and cook 2 more minutes until the cheese melts.
7. Lift it out, cut in half, and eat while hot.

Protein: about 24 g per serving. Cost: about $1 per serving."""


def build_entry() -> str:
    """Return the recipe entry text exactly as it will be written."""
    return ENTRY


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
