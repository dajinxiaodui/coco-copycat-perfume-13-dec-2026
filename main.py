#!/usr/bin/env python3
"""Write one short, original DIY perfume recipe to /output/entry.txt.

The blend is built bottom-up on purpose: heavy base oils go in first so
the bright citrus top notes are not lost while measuring, and the heart
sits between them in roughly equal weight. Drop counts total 56, about
2.8 ml of oil in 25 ml of alcohol -- a gentle eau-de-parfum strength a
beginner can adjust by two or three drops at a time.
"""

import os
from pathlib import Path

# Kept deliberately plain: every note named in the brief appears once,
# with an amount a first-time mixer can count on a dropper.
ENTRY = """Rose-Citrus Patchouli — an original Coco Mademoiselle-inspired blend

Need: 30 ml dark spray bottle, funnel, dropper, 25 ml perfumer's alcohol (or 190-proof vodka), oils below (fragrance oils: lychee, vanilla, white musk; essential oils: the rest).

1. Base, into the empty bottle: patchouli 6 drops, vetiver 3, vanilla 5, white musk 6. Swirl 10 seconds — the warm, lasting floor.
2. Heart: May rose 8, jasmine 6, lychee 4. Swirl; lychee should peek out, not shout.
3. Top: Sicilian (sweet) orange 10, FCF bergamot 8. Pour in the alcohol, cap, shake 30 seconds.
4. Label with the date; rest dark 7-14 days, shaking daily. Test on a paper strip. Too sharp? +2 vanilla. Too flat? +3 orange.

Safety: patch-test your inner arm first; keep away from flame and eyes; stop if it irritates."""


def main() -> None:
    # The gate reads exactly this file; locally MAKEFUN_OUTPUT_DIR can
    # stand in for /output so the same code path is exercised.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

    count = len(ENTRY)
    assert 1 <= count <= 800, f"entry is {count} chars, gate allows 1-800"
    print(ENTRY)
    print(f"\n[{count} characters, within the 1-800 gate]")


if __name__ == "__main__":
    main()
