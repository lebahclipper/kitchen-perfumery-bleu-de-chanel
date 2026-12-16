#!/usr/bin/env python3
"""Write a short inspired-by perfume recipe to the output directory."""
import os
from pathlib import Path

RECIPE = """Blue Hour — original inspired-by blend, 30 g, ~15% oils
Weigh (0.01 g scale) into a glass bottle:
25.50 g perfumer's alcohol; 1.35 g cedarwood; 0.90 g sandalwood; 0.45 g incense; 0.70 g lemon; 0.70 g grapefruit; 0.25 g ginger; 0.15 g mint (all oils).
Mix: alcohol first, then cedarwood, sandalwood, incense; swirl. Add ginger, lemon, grapefruit, mint last to keep its cool lift bright. Cap, shake 30 seconds.
Macerate 14 days in the dark, shaking gently daily in week one. Rest 2 days, coffee-filter into a spray bottle, label/date it. Citrus-mint opens, ginger warms, dry woods and incense linger.
Safety: patch-test one dab inside the elbow; wait 24 hours, stop if red/itchy. Citrus may irritate sun-exposed skin: spray covered skin, avoid eyes/broken skin, keep from flame/children.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
