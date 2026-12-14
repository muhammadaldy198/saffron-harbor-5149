#!/usr/bin/env python3
"""
Coco Mademoiselle-inspired perfume recipe generator.
Writes the final recipe to /output/entry.txt
"""
import os

def main():
    recipe = """GLYCERIN-BRIDGED COCO MADEMOISELLE

15ml spray. Glycerin suspends lychee so it blooms with florals instead of vanishing with citrus—extending this elusive note into the heart.

BASE: 3 drops patchouli + 3 vetiver + 4 vanilla absolute + 6 white musk oil.

LYCHEE BRIDGE: Stir 3 drops lychee oil into 6 drops vegetable glycerin until milky, add to bottle. Glycerin delays lychee evaporation 10-20min.

HEART: Add 8 drops May rose absolute + 7 jasmine sambac.

TOP: Add 6 drops FCF bergamot + 5 Sicilian orange oil. Top to 15ml with perfumer's alcohol (or 95% ethanol).

REST: Shake well, rest 3 days sealed, shaking daily. Spray atomizes into fine mist.

WEAR: 1min=citrus, 15min=lychee-rose-jasmine, 90min=musk-vanilla-wood. Patch test 24hr first. FCF bergamot avoids photosensitivity."""

    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(recipe)
    
    print(f"Recipe written to /output/entry.txt ({len(recipe)} characters)")

if __name__ == '__main__':
    main()
