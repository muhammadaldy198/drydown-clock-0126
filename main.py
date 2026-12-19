"""Black Opium inspired recipe: drydown-clock plus rescue clinic.

Second-turn finishing edit: entrypoint authored in this session,
recipe text unchanged from the locked candidate.

Counting ranked 4929/6104 with a static occasion recipe, so this
candidate changes class: the wearer reads the scent as a clock
(0 min pear/pepper, 20 min florals, 2 h coffee, 6 h vanilla base)
and gets a rescue clinic for the two beginner failure modes.
"""

import os

RECIPE = (
    "Wear it like a clock: 0 min pear + pink pepper sparkle, 20 min jasmine "
    "and orange blossom, 2 h black coffee, 6 h vanilla over patchouli and cedar.\n"
    "20g spray bottle, 20% concentrate: vanilla absolute 1.2g, jasmine absolute "
    "0.6g, orange blossom absolute 0.6g, coffee absolute 0.4g, pear fragrance oil "
    "0.4g, patchouli oil 0.4g, cedarwood oil 0.3g, pink pepper oil 0.1g, "
    "perfumer's alcohol 16.0g.\n"
    "Rest vanilla, coffee, patchouli, cedar in alcohol 10 days dark, shaking "
    "daily; chill 24h, decant clear liquid, then add pear, pink pepper, jasmine, "
    "orange blossom; rest 4 more days so the clock keeps its order.\n"
    "Rescue: too sharp after day 14, add 0.2g vanilla absolute; too sweet, add "
    "0.1g coffee absolute; re-rest 3 days either way.\n"
    "Patch-test 24h; keep from flame, eyes, broken skin; obey supplier skin-safe "
    "limits. Two sprays, then let the hours do the work."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
