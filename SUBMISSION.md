# Submission — Erdős Problem #714 (partial, finite regime)

**Claim.** ex(10; K_{3,3}) = 30, ex(12; K_{4,4}) = 49,
ex(14; K_{5,5}) = 73, and 100 ≤ ex(16; K_{6,6}) ≤ 101, where
ex(n; K_{r,r}) is the largest number of edges in an n-vertex graph
with no copy of K_{r,r}. This is the n = 2r+4 finite regime; it says
nothing about the asymptotic question of #714, which remains open.

**Proof sketch.** With H the complement of G and m = |E(H)|, G is
K_{r,r}-free iff no two disjoint r-sets have zero H-edges between them.
Deleting one vertex gives a valid complement on 2r+3 vertices, so
e(H − v) ≥ m′(r), the exact minimum missing-edge count at n = 2r+3
(m′(3..6) = 12, 14, 15, 16; submission 275juv, reviewed 23 Dec 2026,
exactness for r ≤ 6 confirmed by the reviewer's exhaustive search).
Averaging over v gives m ≥ ⌈(2r+4)m′(r)/(2r+2)⌉ = 15, 17, 18, 19 for
r = 3, 4, 5, 6. Explicit H with m = 15, 17, 18, 20 are in
`witnesses.json`; the first three meet the bound, proving exactness,
and the fourth gives the stated bounds for r = 6.

**How to check.** `python3 verify.py` (standard library only) rebuilds
G = complement of H and tests every pair of disjoint r-sets directly
from the definition, checks the averaging arithmetic, and runs
negative/positive controls. `search_sat.py` + `logs/search.log`
document how the witnesses were found (SAT, python-sat); the search is
not part of the proof.

**Novelty.** Searches on 24 December 2026 found prior finite-regime
results only up to n = 2r+3 (n ≤ 2r+1 working report; n = 2r+2 verified
submission pmfrqk; n = 2r+3 submission 275juv) and no determination at
n = 2r+4 or of ex(12; K_{4,4}) / ex(14; K_{5,5}) / ex(16; K_{6,6}).
Bounded search, not a proof of priority.

**Disclosure.** This work was produced with AI assistance
(Muse Spark 1.3), authorised by David Balsa, who did not personally
check the mathematics. It is not peer reviewed. It is a partial finite
result, not a complete solution of Erdős Problem #714 and not a prize
claim.

— David Balsa <davidbp87@gmail.com>

Repository: https://github.com/davidbp87-droid/erdos-714-exact-2r-plus-4


Correction (2026-12-24, review i2q9oj): ex(12; K_{4,4})=49 is already in Zenodo record 25545931 (22 December 2026), cited here. As far as the reviewer found, the r=5 value and the r=6 bounds in this package are ours.
