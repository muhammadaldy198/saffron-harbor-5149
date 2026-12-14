#!/usr/bin/env python3
"""
Coco Mademoiselle-inspired perfume recipe generator.
Writes the final recipe to /output/entry.txt
"""
import os

def main():
    recipe = """GLYCERIN-BRIDGED COCO MADEMOISELLE

10ml roller. Glycerin suspends lychee between oil/alcohol phases so it blooms with florals instead of vanishing with citrus.

BASE (rest 10min): 8 drops patchouli + 6 vetiver + 5 vanilla absolute + 3 white musk + 2ml jojoba. Roll to blend.

LYCHEE BRIDGE: Mix 4 drops lychee oil into 8 drops vegetable glycerin until milky, add to roller. Glycerin delays evaporation, holding lychee active through minutes 5-30.

HEART: Add 7 drops May rose absolute + 6 jasmine sambac. Roll.

TOP: Add 5 drops FCF bergamot + 4 sweet orange. Top with ~7ml perfumer's alcohol (or 190-proof).

WEAR: 1min=bright citrus, 10min=lychee-rose-jasmine heart, 60min=soft wood-vanilla base. Patch test 24hr first. FCF bergamot avoids photosensitivity. Keeps 5 months sealed."""

    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(recipe)
    
    print(f"Recipe written to /output/entry.txt ({len(recipe)} characters)")

if __name__ == '__main__':
    main()
