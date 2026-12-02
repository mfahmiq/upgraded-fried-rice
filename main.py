#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe entry for make.fun competition
u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.

Writes one complete fried rice recipe to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to ./out/entry.txt when
/output is not writable). Deterministic, Python 3 stdlib only, no network,
no secrets.

The recipe: Tom Yum Prawn Fried Rice. It won an internal pairwise
tournament over 16 candidate recipes (see TOURNAMENT.md), judged against
the published judge brief in weight order: completeness, flavour,
inventiveness, beginner clarity, then variations + tips. Tom yum paste
reframes the whole dish as sour-spicy Thai instead of the usual
soy-and-egg formula, while fish sauce, lime and chilli keep it balanced
and deeply savoury; the steps give exact amounts, heat levels and times
a first-time cook can follow without guessing.
"""

import os
import sys

# The champion recipe: 1-1000 characters of UTF-8 text, not only
# whitespace, per the competition gate. Exact amounts for the sauce, the
# protein, the vegetables, the egg and the aromatics; step-by-step cooking
# with times and heat levels; two variation ideas; and three tips for
# grains that stay separate, smoky and never soggy.
RECIPE = (
    "TOM YUM PRAWN FRIED RICE — Serves 2.\n"
    "Sauce: 1 tbsp tom yum paste, 1 tbsp fish sauce, 1 tsp lime juice, "
    "1/2 tsp sugar, 1/2 tsp chilli flakes.\n"
    "You need: 2 cups cold day-old rice, 2 eggs, 150g prawns, peeled, "
    "1 tomato, diced, 4 spring onions, 3 garlic cloves, 1 red chilli, "
    "sliced.\n"
    "1. Beat eggs with a pinch of salt; scramble in 1 tbsp hot oil on high "
    "heat, 30 seconds, remove.\n"
    "2. Same wok, 1 tbsp oil, high heat: fry prawns 1 minute each side "
    "until pink, remove.\n"
    "3. Fry garlic, chilli and tom yum paste 30 seconds; add tomato and "
    "rice, press and flip 2 minutes.\n"
    "4. Pour sauce around the wok edge, toss 1 minute; fold in prawns, "
    "egg and spring onions, 30 seconds. Serve with lime wedges.\n"
    "Variations: swap prawns for chicken; add straw mushrooms.\n"
    "Tips: 1) Cold rice, never fresh — wet grains steam, not fry. "
    "2) Wok screaming hot before the oil — smoke means wok hei. "
    "3) Never crowd the wok; fry in batches so grains stay separate."
)


def validate(text: str) -> None:
    """Verify the entry against the gate: UTF-8 text, 1-1000 characters,
    not only whitespace.

    Called twice: once on the recipe string in memory, and once on the
    text read back from the written file, so a write error cannot slip
    through.
    """
    if not text or not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    encoded = text.encode("utf-8")  # raises if not valid UTF-8 text
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-1000")
    if text.strip() != text:
        raise SystemExit("entry has leading/trailing whitespace")
    print(f"validate OK: {len(text)} chars, {len(encoded)} bytes")


def write_entry(text: str, out_dir: str) -> str:
    """Write the recipe to ``entry.txt`` in ``out_dir`` and verify the
    file on disk, byte for byte, before returning its path.

    The read-back check is the point: it proves the bytes the gate will
    read are the bytes we validated, not just the string we intended.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Verify what was actually written, not just what we intended.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("written entry differs from the recipe")
    validate(written)
    print(f"wrote {path}")
    return path


def main() -> None:
    validate(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        write_entry(RECIPE, out_dir)
    except OSError:
        # /output is not writable in this environment; fall back to ./out.
        write_entry(RECIPE, "./out")


if __name__ == "__main__":
    main()
