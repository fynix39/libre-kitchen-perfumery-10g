#!/usr/bin/env python3
"""Write one short inspired-by Libre kitchen-perfumery recipe."""

import os
import stat

RECIPE = """10g Libre-Inspired Kitchen Perfume for a First Maker
Original inspired-by blend (not proprietary); fragrance/essential oils only.
Top: lavender 0.30g, mandarin 0.25g, blackcurrant 0.10g, petitgrain 0.15g.
Heart: lavender 0.20g, orange blossom 0.30g, jasmine 0.20g.
Base: musk 0.20g, vanilla 0.15g, cedar 0.10g, ambergris substitute (ambroxan-type) 0.05g.
Perfumer's alcohol 8.00g; total 2.00g oils + 8.00g alcohol = 10.00g.
1. Zero a 0.01g scale under a clean glass spray bottle. Weigh in base, heart, then top oils; add alcohol last.
2. Cap, swirl until clear, label with the date, and macerate 14 days cool and dark, swirling daily in week one; then fit the spray top.
Patch test: dab inside one elbow, wait 24 hours; if itching, redness or burning, rinse off and do not use.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
