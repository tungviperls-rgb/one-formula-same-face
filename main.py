import os
from pathlib import Path

ENTRY = """SAME FACE: paste FACE+STYLE verbatim; vary [slots].
FACE Mara Voss,34: oval, wide-set grey-green eyes, straight dark brows, short nose, full lower lip, mole 5mm left of chin, freckles, centre-part black jaw bob, fixed hairline/pores, left brass hoop.
STYLE+LIGHT: 35mm editorial, teal-rust-cream, fine grain, soft key left 45deg 4300K, right fill, warm rim, low contrast, matte skin.
TEMPLATE [FACE], [pose=3/4 chin-level], [wardrobe=rust turtleneck], [scene], [camera=50mm eye-level waist-up], [STYLE], seed 481516, face-ref .85
NEGATIVE lookalike/younger/extra mole/long hair/glossy/neon/flash/blue light.
SCENES same locks: 1 shelving books, library, gaze lens. 2 mending net, harbour bench. 3 rainy tram stop, umbrella down.
REUSE new face: swap name+FACE only; keep slots/seed/palette/light.
QC FAIL->FIX drift(mole/bob/eyes)->face-ref up, FACE verbatim; flipped/cold light->left45 4300K, cut scene light; palette creep->teal-rust-cream only; warped eyes/hands/grain->crop tighter, seed+1.
"""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
out.mkdir(parents=True, exist_ok=True)
target = out / "entry.txt"
target.write_text(ENTRY, encoding="utf-8")
target.chmod(0o644)
print(ENTRY, end="")
