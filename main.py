"""Entry for make.fun bounty: The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example
(studio-quality e-commerce product photo) to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1-780
characters, not only white space. Judge brief: under 120 words in all.

Design notes: every photographic decision is a bracketed slot --
product, surface, background, lighting and its direction, camera
angle, lens, aspect crop, style and colour palette -- while the
fixed words carry the quality guards a seller should never have to
retype (soft shadows, product centred and fully sharp, crisp edges,
no text / hands / extra props). The filled example resolves every
slot on one specific small product so the scene is shootable as-is.
"""

import os

ENTRY = (
    "FORMULA \u2014 Studio photo of [PRODUCT] on [SURFACE], against "
    "[BACKGROUND]. Light: [LIGHTING] from [DIRECTION], soft shadows. "
    "Camera: [ANGLE], [LENS] lens, product centred and fully sharp, "
    "[ASPECT] crop. Style: [STYLE], [PALETTE] colours, crisp edges, "
    "no text, no hands, no extra props. Swap only the bracketed "
    "words for any product.\n"
    "EXAMPLE \u2014 Studio photo of a matte black mug on pale oak, "
    "against warm-white paper. Light: diffused daylight from the "
    "left, soft shadows. Camera: three-quarter view, 85mm lens, "
    "product centred and fully sharp, square crop. Style: minimal "
    "premium, black-and-cream colours, crisp edges, no text, no "
    "hands, no extra props."
)

MAX_CHARS = 780
MAX_WORDS = 120


def main() -> None:
    # Self-checks mirroring the sealed gate and the judge brief:
    # 1-780 chars, non-blank, under 120 words.
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise ValueError(
            f"entry text is {len(text)} chars; must be 1-{MAX_CHARS}"
        )
    words = len(text.split())
    if words >= MAX_WORDS:
        raise ValueError(f"entry text is {words} words; must be under {MAX_WORDS}")
    # Slot discipline: the formula must lock every photographic
    # decision the brief names, and the example must resolve them
    # all (no leftover brackets in the filled example).
    formula, _, example = text.partition("\n")
    for slot in ("[PRODUCT]", "[SURFACE]", "[BACKGROUND]", "[LIGHTING]",
                 "[DIRECTION]", "[ANGLE]", "[LENS]", "[ASPECT]",
                 "[STYLE]", "[PALETTE]"):
        if slot not in formula:
            raise ValueError(f"formula is missing slot {slot}")
    if "[" in example or "]" in example:
        raise ValueError("example still contains an unresolved slot")
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
