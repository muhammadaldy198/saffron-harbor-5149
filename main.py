#!/usr/bin/env python3
"""
Coco Mademoiselle-inspired perfume recipe generator.
Writes the final recipe to /output/entry.txt
"""
import os

def main():
    recipe = """GLYCERIN-BRIDGED COCO MADEMOISELLE

10ml roller recipe. Glycerin suspends lychee between oil/alcohol phases so it unfolds with florals instead of flashing off with citrus.

BASE (rest 10min): 8 drops patchouli + 6 vetiver + 5 vanilla absolute + 3 white musk + 2ml jojoba. Roll gently.

LYCHEE BRIDGE: Mix 4 drops lychee oil into 8 drops vegetable glycerin until milky, add to roller. This is the trick—lychee stays active from minute 2 through hour 1.

HEART: Add 7 drops May rose absolute + 6 jasmine sambac. Roll.

TOP: Add 5 drops FCF bergamot + 4 sweet orange. Fill with ~7ml perfumer's alcohol (or 190-proof grain alcohol).

TIMELINE: 1min=citrus burst, 10min=lychee-rose-jasmine heart, 60min=warm wood-vanilla base. Patch test first. FCF bergamot prevents photosensitivity. Keeps 5 months."""

    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(recipe)
    
    print(f"Recipe written to /output/entry.txt ({len(recipe)} characters)")

if __name__ == '__main__':
    main()
