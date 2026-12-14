# Glycerin-Bridged Coco Mademoiselle Perfume Recipe

[![make.fun entry](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/muhammadaldy198/saffron-harbor-5149)](https://make.fun/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/muhammadaldy198/saffron-harbor-5149)
[![rank](https://make.fun/rank/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/muhammadaldy198/saffron-harbor-5149)](https://make.fun/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/muhammadaldy198/saffron-harbor-5149)
[![reward](https://make.fun/reward/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/muhammadaldy198/saffron-harbor-5149)](https://make.fun/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/muhammadaldy198/saffron-harbor-5149)

A beginner-friendly DIY perfume recipe inspired by Coco Mademoiselle, featuring an innovative glycerin-bridge technique to keep lychee present throughout the fragrance's development—from citrus top notes through floral heart to woody-vanilla base.

## Description

This entry presents an original homemade perfume blend capturing the spirit of Coco Mademoiselle's signature notes: Sicilian orange and bergamot (top), May rose, jasmine, and lychee (heart), and patchouli, vetiver, vanilla, and white musk (base).

The recipe's distinctive mechanism uses vegetable glycerin to suspend lychee fragrance oil between the oil and alcohol phases, solving the common problem of lychee evaporating too quickly. This allows the lychee note to bridge from the opening citrus through the floral heart and into the base notes.

## Usage

Run the main script to generate the recipe:

```bash
python3 main.py
```

This writes the complete recipe (795 characters) to `/output/entry.txt` in UTF-8 encoding.

## Testing

Run the test suite to validate the entry:

```bash
python3 test_entry.py
```

The test verifies:
- Character count is between 1 and 800
- Content is not only whitespace
- All 9 required notes are present (orange, bergamot, rose, jasmine, lychee, patchouli, vetiver, vanilla, musk)

## License

MIT License - see LICENSE file for details.
