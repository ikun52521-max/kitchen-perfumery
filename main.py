#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by recipe (not affiliated)."""

RECIPE = """Midnight Pantry — inspired by Black Opium's coffee-vanilla mood
Makes ~30 g eau de parfum. Weigh everything:
- Perfumer's alcohol 190-proof: 24.0 g
- Vanilla absolute 10%: 2.4 g
- Coffee CO2 extract: 0.9 g
- Jasmine sambac absolute 10%: 1.2 g
- Orange blossom absolute 10%: 0.6 g
- Pear accord: 0.15 g
- Pink pepper oil: 0.3 g
- Patchouli oil: 0.45 g
- Cedarwood oil: 0.6 g
- Distilled water: 0.4 g
Method:
1. Sanitise glass bottle; add oils/absolutes, heaviest last.
2. Swirl 2 min; add alcohol in 3 pours, swirling between.
3. Add water, cap, shake 30 sec.
4. Macerate dark/cool 4 weeks: shake daily week 1, then weekly.
5. Chill overnight, paper-filter, bottle in amber spray.
Patch test inner elbow, wait 24 h; stop if red/itchy. Avoid broken
skin, eyes, flame. Personal use; check IFRA oil limits.
Bright pear-pepper, jasmine heart, coffee-vanilla drydown.
Too sweet? Next batch: vanilla -0.3 g, cedar +0.3 g."""

def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, len(text)
    import os
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(len(text))

if __name__ == "__main__":
    main()
