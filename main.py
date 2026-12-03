#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — Spicy Mediterranean omelette.

Writes one complete omelette recipe as plain text to entry.txt.
Pure Python 3 stdlib, no network, no reads outside the repo, deterministic.

The recipe gives exact amounts, step-by-step cooking with times and
heat, two variations, and three tips for a fluffy, golden omelette.
Output goes to $MAKEFUN_OUTPUT_DIR if set, else /output if it exists,
else ./out — matching the competition's entry contract.
"""
import os

RECIPE = """SPICY MEDITERRANEAN OMELETTE (serves 1)

3 eggs, 1 tbsp milk, 1/2 tsp smoked paprika, salt, pepper, 1 tbsp olive oil, 1 small red chilli (chopped), 6 cherry tomatoes (halved), 40g feta, 8 Kalamata olives (halved), parsley, lemon zest.

1. Whisk eggs, milk, paprika, salt and pepper 30 sec.
2. Heat oil in a 20cm pan on medium-high, 1 min, until shimmering.
3. Fry chilli and tomatoes 1 min until soft.
4. Add eggs, swirl to cover, turn heat to medium-low.
5. Cook 1 min, stirring edge to centre.
6. When the top is just set but glossy, scatter feta and olives over one half.
7. Fold, plate, rest 30 sec. Top with parsley and zest.

VARIATIONS
1. Harissa & spinach: use 1 tsp harissa instead of paprika; add spinach with the tomatoes.
2. Halloumi & peppers: swap feta for 40g grilled halloumi; add 2 tbsp roasted peppers.

TIPS
1. Stay medium-low once eggs are in — high heat makes rubber.
2. Remove while the top looks wet; it sets as it rests.
3. Heat the pan fully first, or the eggs stick.
"""


def main():
    text = RECIPE
    # Gate: UTF-8 text, 1-1000 characters, not only whitespace.
    assert text.strip(), "recipe must not be only whitespace"
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} outside 1-1000"
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./out"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
