#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe — make.fun entry.

Three candidate concepts, duelled on the judge criteria
(1 = valid vanilla-coffee kitchen recipe, 2 = balanced luxury aroma,
3 = clear/reproducible exact quantities, 4 = originality,
5 = safe room-only + vivid scent description):

A) Simmer pot: water + ground coffee + vanilla extract + cinnamon on
   the stove. Strong throw, but the most obvious format of all (weak
   on 4), ties up a burner, fades within an hour, and coffee easily
   turns bitter/dominant (weak on 2).
B) Oil reed diffuser: coffee-infused cooking oil + vanilla extract +
   bamboo skewers. Greasy, vanilla barely dissolves in oil so coffee
   wins (weak on 2), slow and messy to reproduce exactly (weak on 3).
C) Toasted scented-salt jar: coarse salt as a dry scent carrier that
   absorbs vanilla extract and releases it slowly; lightly cracked,
   dry-toasted coffee beans give roasted depth without bitterness;
   brown sugar + cocoa round it toward caramel; orange zest and
   cardamom add a bright luxury lift so neither coffee nor vanilla
   dominates. Original carrier choice (strong on 4), gram-exact and
   repeatable (strong on 3), no heat/flame/solvent needed day to day,
   lasts weeks (strong on 2 and 5).

Winner: C — the only concept that is simultaneously balanced,
original, precisely reproducible and safely room-only.
"""

import os

# Revision (IO fix, submit session): added os.umask(0o022) before
# writing so entry.txt is world-readable regardless of the runner's
# default umask, kept MAKEFUN_OUTPUT_DIR fallback /output and explicit
# chmod 0o644. Recipe TEXT unchanged byte-for-byte.
TEXT = """Toasted Vanilla-Coffee Salt Jar (room scent only)
Need: 200 g coarse salt; 30 g coffee beans, cracked; 1 tsp vanilla extract; 1 tbsp brown sugar; 1 tsp cocoa; 1/2 cinnamon stick, broken; 3 cardamom pods, crushed; 1 tsp dried orange zest.
1. Dry-toast beans, cinnamon, cardamom on low heat 2 minutes until fragrant; cool 5 minutes.
2. In a 500 ml jar stir salt, sugar, cocoa, zest; drizzle in vanilla, mix until evenly damp.
3. Fold in toasted mix; cover mouth with muslin and a band.
4. Place in room; shake each morning. Boost: stand jar in hot tap water 10 minutes. Refresh 1/2 tsp vanilla weekly; remake after 4 weeks.
Scent: roasted espresso melted into creamy vanilla-caramel, lifted by orange and cardamom - a quiet hotel lounge by a patisserie. Keep from skin, food, flames."""


def main() -> None:
    os.umask(0o022)
    assert 1 <= len(TEXT) <= 800, f"entry must be 1-800 chars, got {len(TEXT)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
