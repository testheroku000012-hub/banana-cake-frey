#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun program/v1 entry.

Writes the recipe to /output/entry.txt (and to ./output/entry.txt).
No network, no secrets, no input data: the text is embedded below.
"""
import os

ENTRY = """One Pound Banana Cake

INGREDIENTS
1 lb (453g) plain flour; 1 lb (453g) butter, softened; 1 lb (453g) caster sugar; 1 lb (453g) eggs (about 8), beaten; 1 lb (453g) very ripe bananas (about 4), mashed; 2 tsp baking powder; 1 tsp vanilla; pinch of salt.

METHOD
Heat oven to 180C (160C fan/350F). Line a 23cm round tin. Cream butter and sugar 4 min until pale. Beat in eggs gradually, then vanilla. Stir in bananas, fold in flour, baking powder and salt until just combined. Bake 55-65 min until golden and a skewer comes out clean. Cool 10 min in tin, then on a rack. Slice warm: buttery, tender, deep banana aroma.

VARIATIONS
1. Chocolate: swap 50g flour for cocoa, add 100g dark choc chips.
2. Walnut spice: 100g chopped walnuts, 1 tsp cinnamon.

TIPS
1. Moist crumb: black-spotted bananas; stop mixing once flour disappears.
2. Even rise: weigh everything, use room-temp eggs, don't open the oven before 45 min.
3. Banana flavour: mash by fork, leave lumps; the salt makes banana sing."""

assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, must be 1-1000"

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
