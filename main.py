#!/usr/bin/env python3
"""Lychee at Dawn: an inspired-by Coco Mademoiselle DIY perfume entry.

Writes one fixed recipe to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output). Deterministic, stdlib only, no network or input files.
The recipe text is UTF-8 and stays inside the 1-800 character gate.
"""

import os
import stat

RECIPE = """Lychee at Dawn - 10 ml spray, inspired by Coco Mademoiselle (not its formula)
Need: 10 ml spray bottle, pipette, skin-safe oils, perfumer's alcohol.
TOP: Sicilian orange 6 drops, bergamot FCF 4.
HEART: May rose 5, jasmine 4, lychee fragrance oil 3.
BASE: patchouli 3, vetiver 1, vanilla 2, white musk oil 2. (30 drops)
1. Add base and heart oils, then 8.5 ml perfumer's alcohol. Cap; roll 20 seconds.
2. Rest 24-48 hours, cool and dark; roll daily. Musk settles, flowers stay fresh.
3. Wearing morning, add orange and bergamot last - citrus-last keeps the opening bright. Roll, wait 1 hour, spray: about 15% perfume.
Safety: IFRA-compliant skin-safe oils only. Patch-test inside the elbow; wait 24 hours. Alcohol is flammable: no flames, ventilate. Keep from eyes/children; stop if skin reddens.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(text.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
