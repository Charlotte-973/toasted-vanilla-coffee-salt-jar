#!/usr/bin/env python3
"""A flame-free vanilla and coffee room scent, built around salt.

Why salt carries this recipe
----------------------------
Coarse crystals do three useful jobs at once. Their rough faces
hold a thin film of vanilla extract, their dry bulk keeps that
film from pooling, and a daily shake exposes fresh surfaces so
the fragrance keeps drifting out instead of fading after day one.

Balance, not volume
-------------------
Coffee can bully a small room, so the beans stay cracked rather
than ground: less surface area, a rounder roast note, and none
of the stale bitterness fine grounds release. Brown sugar and
cocoa pull the middle toward caramel. Orange zest and cardamom
sit on top as a bright, slightly spiced lift. Vanilla ties the
layers together without turning the jar into a dessert candle.

Practical points
----------------
Everything is weighed or spooned, the jar is an ordinary kitchen
size, and there is no burner, wick, reed oil, or solvent to
manage. Warm tap water around the glass is the only booster,
and a weekly half-teaspoon of vanilla keeps the carrier charged
for about a month before a fresh batch is worth mixing.

Safety stays simple: the jar perfumes a room only. It is not a
skin product, not a food, and it never sits near an open flame.
"""

import os

# Submit-session revision: the first version relied on whatever
# permission mask the runner happened to use. Setting the mask
# explicitly, then fixing the mode after writing, makes the
# output readable on every host. The recipe text is untouched.
OUTPUT_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 800
TEXT = """Toasted Vanilla-Coffee Salt Jar (room scent only)
Need: 200 g coarse salt; 30 g coffee beans, cracked; 1 tsp vanilla extract; 1 tbsp brown sugar; 1 tsp cocoa; 1/2 cinnamon stick, broken; 3 cardamom pods, crushed; 1 tsp dried orange zest.
1. Dry-toast beans, cinnamon, cardamom on low heat 2 minutes until fragrant; cool 5 minutes.
2. In a 500 ml jar stir salt, sugar, cocoa, zest; drizzle in vanilla, mix until evenly damp.
3. Fold in toasted mix; cover mouth with muslin and a band.
4. Place in room; shake each morning. Boost: stand jar in hot tap water 10 minutes. Refresh 1/2 tsp vanilla weekly; remake after 4 weeks.
Scent: roasted espresso melted into creamy vanilla-caramel, lifted by orange and cardamom - a quiet hotel lounge by a patisserie. Keep from skin, food, flames."""


def check_length(payload):
    size = len(payload)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise AssertionError(
            "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, size)
        )
    return size


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, OUTPUT_NAME)


def main():
    """Validate the recipe, then write it where the runner expects."""
    os.umask(0o022)
    check_length(TEXT)
    target = destination()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
