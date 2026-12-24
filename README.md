# Erdős Problem #714 — exact ex(2r+4; K_{r,r}) for r = 3, 4, 5, and bounds for r = 6

Erdős Problem #714 asks whether, for every fixed r ≥ 2,
ex(n; K_{r,r}) ≫ n^{2−1/r}, where ex(n; K_{r,r}) is the maximum number
of edges in an n-vertex graph with no (not necessarily induced) copy of
K_{r,r}. The matching upper bound is the Kővári–Sós–Turán theorem; the
answer is known for r = 2, 3 and open for r ≥ 4. This note does **not**
address the asymptotic question. It determines the finite near-diagonal
values at n = 2r+4 for r = 3, 4, 5 and narrows r = 6 to two values.

## Result

- ex(10; K_{3,3}) = 30
- ex(12; K_{4,4}) = 49
- ex(14; K_{5,5}) = 73
- 100 ≤ ex(16; K_{6,6}) ≤ 101

## Proof

Let G be K_{r,r}-free on n = 2r+4 vertices, H its complement, and
m = |E(H)|, so |E(G)| = C(n,2) − m. G contains K_{r,r} iff there are
disjoint r-sets A, B with no H-edge between them.

Write m′(r) = C(2r+3,2) − ex(2r+3; K_{r,r}) for the minimum number of
missing edges on 2r+3 vertices. A submission reviewed on
23 December 2026 (https://www.erdosproblemaday.com/submission/275juv)
gives the exact values m′(r) = 12, 12, 14, 15, 16 for r = 2..6, and the
reviewer confirmed exactness for r ≤ 6 by an independent exhaustive
search. (The same submission proves a construction with
r + 4 + ⌈2√(r+3)⌉ missing edges for every r ≥ 3 and conjectures it is
optimal; we only use the exact values for r = 3, 4, 5, 6.)

For every vertex v, H − v is a valid complement on 2r+3 vertices, so
e(H − v) ≥ m′(r). Summing over v, each edge of H is counted n − 2
times, hence (n−2)m ≥ n·m′(r), i.e.

    m ≥ ⌈ n·m′(r) / (n−2) ⌉,   n = 2r+4.

This gives m ≥ 15 (r=3: ⌈10·12/8⌉), m ≥ 17 (r=4: ⌈12·14/10⌉ = ⌈16.8⌉),
m ≥ 18 (r=5: ⌈14·15/12⌉ = ⌈17.5⌉), and m ≥ 19 (r=6: ⌈16·16/14⌉).

The file `witnesses.json` lists explicit graphs H with
m = 15, 17, 18, 20 for r = 3, 4, 5, 6 respectively, each with no two
disjoint r-sets joined by zero H-edges; their complements are therefore
K_{r,r}-free with C(n,2) − m edges. For r = 3, 4, 5 the witness meets
the averaging bound, proving exactness. For r = 6 the witness gives
ex(16; K_{6,6}) ≥ 100 against the upper bound 101; whether an
H with m = 19 exists is left open here (SAT searches at m = 19 did not
finish within the time budget; see `logs/search.log`).

## Verification

`python3 verify.py` (standard library only) checks everything from the
definition, by a different code path from the search: it builds
G = complement of H explicitly and tests every pair of disjoint r-sets
for a complete bipartite subgraph, checks the averaging arithmetic, and
runs negative controls (empty/matching/single-edge H must be rejected)
and a positive control (complete H must be accepted). Output:
`logs/verify.log`, ending in `ALL CHECKS PASS`.

`search_sat.py` is the SAT encoding that found the witnesses
(python-sat; CaDiCaL/Glucose). It is not needed for verification: the
witnesses plus the cited exact values m′(3..6) and the averaging
argument are the whole proof. Exact commands and solver statistics are
in `logs/search.log`.

## Novelty check

Prior finite-regime work found in searches on 24 December 2026 covers
n ≤ 2r+1 (working report, July 2026), n = 2r+2 for every r ≥ 2
(verified submission, reviewed 23 December 2026,
https://www.erdosproblemaday.com/submission/pmfrqk), and n = 2r+3
exact for 2 ≤ r ≤ 8 with a general construction
(https://www.erdosproblemaday.com/submission/275juv). Searches for
n = 2r+4 and for ex(12; K_{4,4}), ex(14; K_{5,5}), ex(16; K_{6,6})
found no prior determination. This is a bounded search, not a proof
that no earlier source exists. The asymptotic problem #714 remains
open; nothing here bears on it or on any prize.

## Disclosure

Prepared with AI assistance (Muse Spark 1.3) at the authorisation of
David Balsa, who did not personally check the mathematics. Not peer
reviewed. Partial finite result only — not a complete solution of
Erdős Problem #714 and not a prize claim.

Repository: https://github.com/davidbp87-droid/erdos-714-exact-2r-plus-4


Correction (2026-12-24, review i2q9oj): ex(12; K_{4,4})=49 is already in Zenodo record 25545931 (22 December 2026), cited here. As far as the reviewer found, the r=5 value and the r=6 bounds in this package are ours.
