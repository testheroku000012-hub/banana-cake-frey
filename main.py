#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun program/v1 entry.

Writes the recipe to /output/entry.txt (and to ./output/entry.txt).
No network, no secrets, no input data: the text is assembled from
the structured RECIPE data below by build_entry().
"""
import os

# One pound (453g) of each of the five core ingredients — the whole idea.
POUND_GRAMS = 453

RECIPE = {
    "title": "One Pound Banana Cake",
    "ingredients": [
        f"1 lb ({POUND_GRAMS}g) plain flour",
        f"1 lb ({POUND_GRAMS}g) butter, softened",
        f"1 lb ({POUND_GRAMS}g) caster sugar",
        f"1 lb ({POUND_GRAMS}g) eggs (about 8), beaten",
        f"1 lb ({POUND_GRAMS}g) very ripe bananas (about 4), mashed",
        "2 tsp baking powder",
        "1 tsp vanilla",
        "pinch of salt",
    ],
    "method": (
        "Heat oven to 180C (160C fan/350F). Line a 23cm round tin. "
        "Cream butter and sugar 4 min until pale. Beat in eggs gradually, "
        "then vanilla. Stir in bananas, fold in flour, baking powder and "
        "salt until just combined. Bake 55-65 min until golden and a skewer "
        "comes out clean. Cool 10 min in tin, then on a rack. Slice warm: "
        "buttery, tender, deep banana aroma."
    ),
    "variations": [
        "Chocolate: swap 50g flour for cocoa, add 100g dark choc chips.",
        "Walnut spice: 100g chopped walnuts, 1 tsp cinnamon.",
    ],
    "tips": [
        "Moist crumb: black-spotted bananas; stop mixing once flour disappears.",
        "Even rise: weigh everything, use room-temp eggs, don't open the oven before 45 min.",
        "Banana flavour: mash by fork, leave lumps; the salt makes banana sing.",
    ],
}


def build_entry(recipe):
    """Assemble the entry text from the structured recipe data."""
    sections = [
        recipe["title"],
        "INGREDIENTS\n" + "; ".join(recipe["ingredients"]) + ".",
        "METHOD\n" + recipe["method"],
        "VARIATIONS\n"
        + "\n".join(f"{i}. {v}" for i, v in enumerate(recipe["variations"], 1)),
        "TIPS\n"
        + "\n".join(f"{i}. {t}" for i, t in enumerate(recipe["tips"], 1)),
    ]
    return "\n\n".join(sections)


ENTRY = build_entry(RECIPE)

assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, must be 1-1000"
assert len(ENTRY) == 988, f"entry changed: {len(ENTRY)} chars, expected 988"

def main():
    targets = ["/output/entry.txt",
               os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "output", "entry.txt")]
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            print(f"wrote {path} ({len(ENTRY)} chars)")
        except OSError as e:
            print(f"skip {path}: {e}")

if __name__ == "__main__":
    main()
