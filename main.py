"""Donut Duel entry: writes one complete donut recipe to /output/entry.txt.

The recipe is baked into the program as a fixed text (no network, no
environment reads). Baker's percentages for 1 kg high-protein flour:
hydration 55% (400 ml milk + 150 g eggs), yeast 1.1%, salt 1.2%,
sugar 10%, butter 8% — all in the workable range for an enriched dough.
"""

import os

ENTRY = """Golden Pillow Donuts — 1 kg high-protein flour, about 30

DOUGH
1000 g high-protein flour, 11 g instant yeast, 100 g sugar, 12 g salt, 3 eggs (150 g), 400 ml warm milk (35 C), 80 g soft butter, 1 tsp vanilla.

METHOD
1. Mix flour, yeast, sugar, salt. Add eggs, milk, vanilla; knead 8 min until smooth.
2. Beat in butter a little at a time; knead 5 min more until windowpane-thin.
3. Cover; rise 60-90 min warm until doubled.
4. Roll 1.5 cm thick; cut 8 cm rings. Rest on a floured tray 30-40 min until puffy.
5. Fry at 175 C, 60-75 sec per side, until deep golden. Drain on a wire rack.

TOPPINGS
- Glaze: whisk 200 g icing sugar, 3 tbsp milk, 1/2 tsp vanilla; dip warm donuts.
- Cinnamon sugar: toss hot donuts in 150 g sugar + 2 tsp cinnamon.

TIPS
1. Hold oil at 175 C: cooler = greasy, hotter = raw inside. Use a thermometer.
2. Do not over-proof: puffy, not collapsed. Press gently; it springs back slowly.
3. Fry one test donut first; if rings shrink when cut, rest dough 10 min."""

def main() -> None:
    # The sealed gate accepts only UTF-8 text of 1 to 1000 characters.
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside the 1-1000 gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes")

if __name__ == "__main__":
    main()
