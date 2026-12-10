"""Sauvage at Home: one short DIY recipe (20 ml, 15% EDP).

Writes the recipe text to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

RECIPE = """Sauvage at Home — 20 ml, 15% EDP
Blend (drops; 1 drop ≈ 0.05 ml): bergamot 22, Sichuan pepper 5, lavender 13, star anise 3, ambroxan 10, vanilla absolute 7 — 60 drops (3.0 ml). Add oils in order — top first, then heart, then base — into a 30 ml amber glass bottle with a spray cap. Add 17 ml perfumer's alcohol (96%), cap and shake 30 seconds. Macerate 14 days in a cool dark place, shaking daily. Chill 24 h, filter through a coffee filter, rest 48 h before first use. Result: 15% fragrance in alcohol — an eau de parfum.
Safety: patch-test a drop on the inner arm, wait 24 h; alcohol is flammable — no flames, ventilate well, keep from eyes; store upright, cool and dark, away from children."""


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
