#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-By Black Opium Recipe.

Writes one beginner DIY perfume recipe (at most 1000 characters) to
/output/entry.txt, built on the publicly known notes: black coffee,
vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar.
"""

import os

TEXT = """Black Opium-inspired kitchen perfume, 20 g batch (inspired-by, not the original).
Weigh into a clean amber spray bottle: perfumer's alcohol 16.80 g; coffee absolute 0.50 g; vanilla absolute 10% dilution 1.00 g; jasmine absolute 10% 0.50 g; orange blossom absolute 10% 0.40 g; pear accord 0.30 g; pink pepper oil 0.10 g; patchouli oil 0.20 g; cedarwood oil 0.20 g.
Method: add patchouli, cedar, vanilla and coffee first, swirl 30 seconds; add jasmine, orange blossom, pear and pink pepper; top with the alcohol, cap and shake gently. Label with date and ingredients.
Maceration/curing: keep cool and dark 14 days, shaking daily the first week, then rest 7 days; coffee and vanilla round out as pink pepper settles. If cloudy, chill overnight and coffee-filter.
Safety: cosmetic-grade materials only, obey supplier IFRA limits; patch-test one spray on the inner elbow, wait 24-48 hours, stop if red or itchy. Avoid eyes, broken skin, flames; never ingest."""


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
