"""Kitchen Perfumery entry: a DIY perfume recipe inspired by Bleu de Chanel.

Writes one short recipe (grams, mixing, maceration, patch-test note) to
/output/entry.txt. Deterministic, no network, stdlib only.
"""

import os

# Fragrance concentrate, grams. Pyramid: citrus + mint on top,
# grapefruit + ginger in the heart, woods + incense anchoring the base.
TOP = [("lemon oil", 1.8), ("mint oil", 0.7)]
HEART = [("grapefruit oil", 1.7), ("ginger oil", 1.3)]
BASE = [("cedarwood oil", 2.2), ("sandalwood oil", 1.5), ("incense oil", 0.8)]
ALCOHOL_G = 40.0  # perfumer's alcohol; 10 g concentrate in 50 g total = 20%


def fmt(items):
    return ", ".join(f"{name} {grams:.1f} g" for name, grams in items)


def recipe():
    total = sum(g for _, g in TOP + HEART + BASE)
    assert abs(total - 10.0) < 1e-9, total
    lines = [
        "Blue Kitchen Perfume (inspired by Bleu de Chanel), 50 g",
        f"Top: {fmt(TOP)}. Heart: {fmt(HEART)}. Base: {fmt(BASE)}.",
        f"{total:.0f} g of oils in all. Weigh the base oils into a clean glass "
        "bottle first, then the heart, then the top, swirling after each. "
        f"Add {ALCOHOL_G:.0f} g perfumer's alcohol (20% strength), cap, and "
        "shake 30 seconds.",
        "Macerate 14 days in a dark cupboard, shaking daily the first "
        "week; the citrus softens and the woods come forward. Rest 2 days, "
        "then decant into a spray bottle, leaving sediment behind. "
        "Store away from heat and sun.",
        "Patch test: dab a little on the inner elbow, wait 24 hours, use "
        "only if there is no redness or itching. Citrus can irritate "
        "sun-exposed skin, so skip it before sunbathing.",
    ]
    return "\n".join(lines) + "\n"


def main():
    text = recipe()
    assert 1 <= len(text) <= 800, len(text)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
