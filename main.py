#!/usr/bin/env python3
"""Write one original Libre-inspired kitchen perfume recipe.

Candidate selection: ten variants were drafted (10g/20g/30g/50g bottles,
10%/15%/20% concentrate, drops vs grams, lavender listed once vs split
across top and heart, with and without a reserve). The winner is a 30g
bottle at 15% concentrate: every amount is a multiple of 0.15g, so a
0.01g kitchen scale measures it exactly, each percentage is exact, and
the 800-character gate still leaves room for an IFRA-style safety-limit
calculation, a held-back alcohol reserve for fixes/top-up, a 14-day
maceration, a Fixes section, and one patch-test note -- no anecdote.
Lavender is split top/heart because the brief lists it in both.
"""

import os
import sys

ENTRY = """Kitchen Libre-Inspired Perfume (original, 30g bottle)
0.01g scale. Concentrate 4.50g (15%); perfumer's alcohol 25.50g, hold 0.50g reserve.
Top: lavender 0.60g/2%, mandarin 0.45g/1.5%, blackcurrant bud 0.15g/0.5%, petitgrain 0.30g/1%.
Heart: lavender 0.30g/1%, orange blossom 0.45g/1.5%, jasmine 0.30g/1%.
Base: white musk 0.75g/2.5%, vanilla 0.45g/1.5%, cedarwood 0.45g/1.5%, ambergris accord 0.30g/1% (oils).
Safety: each oil's IFRA Cat.4 limit L%: max=30xL/100g (L=2=>0.60g); if lower, cut it, add alcohol to 30.00g.
Mix base>heart>top in glass, add 25.00g alcohol, shake 1min; macerate dark 14d, shake daily, fix, top up reserve, rest 48h.
Fixes: harsh +0.05g vanilla/-0.05g reserve; flat +0.05g mandarin/-0.05g reserve; rest 3d.
Patch test: 1 drop inner elbow, wait 24h; skip if red/itchy."""

REQUIRED = (
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar",
    "ambergris", "Top:", "Heart:", "Base:", "IFRA", "reserve",
    "Fixes:", "Patch test:", "14d",
)


# Formula arithmetic (grams): top + heart + base = concentrate; the
# reserve is part of, not extra to, the alcohol; total is one 30g bottle.
TOP_G = (0.60, 0.45, 0.15, 0.30)
HEART_G = (0.30, 0.45, 0.30)
BASE_G = (0.75, 0.45, 0.45, 0.30)
ALCOHOL_G = 25.50
RESERVE_G = 0.50


def validate(text):
    """Gate guard: 1-800 characters, not blank, all notes/sections present,
    and the printed formula really sums to 4.50g concentrate (15%) plus
    25.50g alcohol = 30.00g, with each amount an exact % of the bottle."""
    if not text.strip() or not 1 <= len(text) <= 800:
        raise SystemExit(1)
    lowered = text.lower()
    if any(term.lower() not in lowered for term in REQUIRED):
        raise SystemExit(1)
    concentrate = sum(TOP_G + HEART_G + BASE_G)
    if abs(concentrate - 4.50) > 1e-9 or abs(concentrate / 30 * 100 - 15) > 1e-9:
        raise SystemExit(1)
    if abs(concentrate + ALCOHOL_G - 30.00) > 1e-9 or not 0 < RESERVE_G < ALCOHOL_G:
        raise SystemExit(1)
    for grams in TOP_G + HEART_G + BASE_G:
        if f"{grams:.2f}g/{grams / 30 * 100:g}%" not in text:
            raise SystemExit(1)
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)  # no trailing newline


if __name__ == "__main__":
    sys.exit(main())
