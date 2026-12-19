# Build log — Kitchen Perfumery: Inspired-by Libre

Gate checked in kit (competition.yaml + RULES.txt): `/output/entry.txt` UTF-8,
1-800 characters, not only whitespace. Kit per-file sha256 verified against
kit.json, including cli/makefun.mjs.

## Candidates considered (~10)
1. 10g bottle, drops instead of grams — rejected: judge wants grams.
2. 20g at 20% concentrate — amounts like 0.37g, percentages messy.
3. 50g at 10% — beginner bottle too big, costlier oils.
4. 30g at 15%, lavender listed once — brief lists lavender top AND heart.
5. 30g at 15%, lavender split 0.60g top / 0.30g heart — chosen skeleton.
6. Anecdote opening ("my grandmother...") — wasted bytes, dropped.
7. Theory of note evaporation — judge says length/theory is not better.
8. No reserve, all alcohol at once — no room for fixes/top-up.
9. Fixed invented IFRA % per oil — replaced with a limit calculation the
   maker applies to their own supplier's Cat.4 figure (max=30xL/100g).
10. 7-day maceration — 14 days is the stronger standard parameter.

## Chosen formula
30.00g total: concentrate 4.50g (15%) + perfumer's alcohol 25.50g, of which
0.50g held as reserve for fixes/top-up. Top 1.50g, heart 1.05g, base 1.95g.
Every amount is a multiple of 0.15g (0.01g scale) and an exact % of 30g
(0.60g=2%, 0.45g=1.5%, 0.15g=0.5%, 0.30g=1%, 0.75g=2.5%). Safety: IFRA-style
cap max=30xL/100g with worked example L=2 => 0.60g; cut and backfill with
alcohol if a supplier limit is lower. Macerate dark 14d, shake daily, fix,
top up reserve, rest 48h. Fixes trade 0.05g vanilla/mandarin against the
reserve, rest 3d. One patch-test note (inner elbow, 24h). No anecdote/meta.
Final text: 793/800 characters, no trailing newline.

## Tests
- Two runs to separate output dirs: byte-identical, 793 bytes/chars.
- Negative: guard exits 1 on 801 chars, blank text, and a missing note.
- Revision after first test: guard extended to verify the formula sums
  (4.50g=15%, +25.50g=30.00g, reserve inside alcohol, each g/% pair printed);
  re-tested, all pass.
