#!/usr/bin/env python3
"""Entry for make.fun: "One Pan, One Perfect Omelette".

Writes one complete omelette recipe as plain text to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

The recipe: exact amounts, steps with times and heat, two
variations, three tips — all inside the 1000-character gate,
written so a first-time cook can follow it without guessing.
"""

import os
import sys

RECIPE = (
    "THE ONE-PAN OMELETTE (serves 1)\n"
    "3 large eggs, 1 tbsp cold butter + 1 tsp for the pan, "
    "2 tbsp grated Gruyere, 1 tbsp chopped chives, pinch of salt, "
    "crack of pepper.\n"
    "1. Whisk eggs + salt 30 sec until uniform, no streaks.\n"
    "2. Melt pan butter in an 8-inch nonstick pan over medium heat "
    "until foaming, 1 min. Swirl to coat.\n"
    "3. Pour in eggs. Stir slowly with a spatula 20 sec, "
    "then let set 30 sec.\n"
    "4. Sprinkle cheese + chives over one half. Fold in thirds, slide "
    "onto a warm plate. Total: 3 min.\n"
    "VARIATIONS: (1) Mushroom-spinach: saute 4 sliced mushrooms + "
    "a handful of spinach 2 min before the eggs. "
    "(2) Smoked salmon-dill: swap the cheese for 2 tbsp cream cheese "
    "+ salmon + dill.\n"
    "TIPS: (1) Cold butter in the eggs makes steam = fluff. "
    "(2) Pull the pan off the heat 10 sec early; leftover heat "
    "finishes it golden, never rubbery. "
    "(3) Never brown the butter; foam, not sizzle, or the eggs toughen."
)


def main() -> int:
    if not (1 <= len(RECIPE) <= 1000):
        print(f"recipe length {len(RECIPE)} out of range 1-1000",
              file=sys.stderr)
        return 1
    if RECIPE != RECIPE.strip():
        print("recipe has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the recipe, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    # Read back and verify: the file must hold exactly the recipe.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != RECIPE:
        print("entry.txt does not match the recipe after writing",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
