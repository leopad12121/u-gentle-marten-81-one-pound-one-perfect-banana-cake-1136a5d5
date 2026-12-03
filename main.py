"""One-Pound Banana Cake recipe generator.

Writes the final recipe text to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output). Deterministic, standard library only.
"""

import os
import sys

RECIPE = (
    "Heat oven to 175°C (350°F). Grease and line a 23cm round tin.\n"
    "You need 1 lb (454 g) each of plain flour, butter, caster sugar, eggs "
    "(about 9) and very ripe bananas, plus 2 tsp baking powder, 1 tsp vanilla, "
    "80 g walnuts, pinch of salt.\n"
    "Toast walnuts 5 min; mash bananas well.\n"
    "Beat butter and sugar 4 min until pale. Add eggs one at a time, then "
    "vanilla and bananas. Fold in flour, baking powder and walnuts until "
    "just combined.\n"
    "Bake 55–65 min until golden and smelling of caramelised banana; a skewer "
    "comes out clean and the top springs back. Brush with 2 tbsp warm maple "
    "syrup; cool 15 min in the tin.\n"
    "Variations: pecans and cinnamon instead of walnuts; or 12 muffins, "
    "20–25 min.\n"
    "Tips — Moist crumb: black-spotted bananas and the hot maple brush keep it "
    "damp for days. Even rise: room-temperature eggs and butter; don't open "
    "the oven for 40 min. Banana flavour: mash bananas 30 min ahead; resting "
    "concentrates their honeyed flavour."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
