#!/usr/bin/env python3
"""Kitchen perfumery: an original Bleu-inspired blend from public notes."""
import os

# Fragrance concentrate, grams. Pyramid: bright citrus/mint top,
# ginger-grapefruit heart, cedar/sandalwood/incense base.
TOP = [("lemon oil", 1.6), ("mint oil", 0.6)]
HEART = [("grapefruit oil", 1.4), ("ginger oil", 1.0)]
BASE = [("cedarwood oil", 2.2), ("sandalwood oil", 1.8), ("incense oil", 1.4)]
ALCOHOL_G = 40.0  # perfumer's alcohol; finished spray is 20% concentrate


def build():
    concentrate = sum(g for _, g in TOP + HEART + BASE)
    assert abs(concentrate - 10.0) < 1e-9, concentrate
    total = concentrate + ALCOHOL_G
    assert abs(total - 50.0) < 1e-9
    lines = [
        "BLUE HOUR PERFUME (inspired-by, not the original formula)",
        "Makes 50 g: 10 g concentrate + 40 g perfumer's alcohol.",
        "Top: lemon oil 1.6 g, mint oil 0.6 g.",
        "Heart: grapefruit oil 1.4 g, ginger oil 1.0 g.",
        "Base: cedarwood oil 2.2 g, sandalwood oil 1.8 g, incense oil 1.4 g.",
        "1. On a 0.1 g scale, weigh base oils into a clean glass bottle, then heart, then top; swirl 30 seconds.",
        "2. Add alcohol, cap, shake 1 minute, label with the date.",
        "3. Macerate 14 days in a dark cupboard; shake daily the first week, then leave still. Rest 2 days before spraying.",
        "Safety: patch-test first - dab a drop on the inner arm, wait 24 hours, stop if it itches or reddens. Keep from eyes, flames, broken skin; citrus can irritate in strong sun, so spray clothes or shaded skin.",
    ]
    text = "\n".join(lines) + "\n"
    assert 1 <= len(text) <= 800, len(text)
    return text


def main():
    text = build()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == text
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
