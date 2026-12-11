#!/usr/bin/env python3
"""Baccarat Rouge 540 home recipe: write one DIY inspired-by blend to /output/entry.txt.

The recipe recreates the scent at home from its public notes (saffron and
jasmine on top, amberwood and ambergris in the heart, fir balsam, cedar,
sugar cane, ambroxan and oakmoss in the base). Proportions add up to a
30 mL EDP at about 20% strength; the text stays under the 1000-char gate.
"""

import os

ENTRY = """BR540 at home \u2014 Saffron, Smoke, and Sugar (30 mL EDP, about 20% strength). Buy the aroma materials from any perfumery supplier.

Blend in a 30 mL dark-glass bottle, in this order:
Top \u2014 saffron infusion 0.3 mL, jasmine absolute 0.6 mL.
Heart \u2014 amberwood 1.5 mL, grey-amber tincture 0.6 mL.
Base \u2014 fir balsam 0.5 mL, cedarwood 0.9 mL, ambroxan 10% solution 1.0 mL, oakmoss 10% solution 0.4 mL, ethyl maltol 0.05 g (the sugar-cane sweetness).
Top up with perfumer's alcohol to 30 mL and swirl.

Macerate 4 weeks in a cool dark cupboard, shaking gently once a week. Chill in the fridge overnight, filter through a coffee filter, then rest 2 days before wearing.

Wear: 2 sprays on warm skin (wrists, neck) \u2014 it blooms for hours. Store cool and dark; use within 12 months. Patch-test first; keep oakmoss low as written, and never wear the undiluted blend."""

# Aromatics: 0.3 + 0.6 + 1.5 + 0.6 + 0.5 + 0.9 + 1.0 + 0.4 = 5.8 mL
# (+ 0.05 g ethyl maltol) in 30 mL, about 19.5% -- "about 20%" as written.


def main():
    # The sealed scorer gates on 1-1000 UTF-8 characters; refuse to emit
    # an entry that would fail it instead of silently writing a bad file.
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, outside the 1-1000 gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
        f.write("\n")
    print(f"wrote {path} ({len(ENTRY) + 1} chars)")


if __name__ == "__main__":
    main()
