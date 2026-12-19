"""Emit the vanilla coffee room scent recipe for the make.fun entry."""

import os
from pathlib import Path

# The recipe itself: kitchen staples only, room use only.
# A gentle simmer, never a rolling boil, keeps the vanilla round
# instead of letting the coffee turn sharp and bitter.
RECIPE = (
    "Velvet Cafe Simmer Pot. You need: 500 ml water, 3 tbsp coarsely ground "
    "dark-roast coffee, 1 split vanilla pod (or 2 tsp vanilla extract), "
    "2 tbsp brown sugar, 1 cinnamon stick, 3 cardamom pods lightly crushed, "
    "and a 2 cm strip of orange peel. Steps: 1) Toast the coffee, cinnamon "
    "and cardamom in a dry pan for 60 seconds until fragrant. 2) Add water, "
    "sugar, vanilla and peel to a small pot with the toasted spices. "
    "3) Bring just to a boil, then drop to the lowest simmer. 4) Let it "
    "steam uncovered for 30-45 minutes, topping up with hot water as needed; "
    "never let it boil dry. Scent: warm espresso softened by creamy vanilla "
    "and caramelised sugar, with a whisper of spice and citrus - like a "
    "quiet Parisian cafe at dusk. Room scent only; do not apply to skin."
)

MAX_CHARS = 800


def main() -> None:
    if not 1 <= len(RECIPE) <= MAX_CHARS:
        raise SystemExit(f"recipe length {len(RECIPE)} outside 1..{MAX_CHARS}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(f"wrote {len(RECIPE)} characters")


if __name__ == "__main__":
    main()
