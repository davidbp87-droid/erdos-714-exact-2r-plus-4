#!/usr/bin/env python3
"""SAT search that produced the witnesses (not needed for verification).

Encoding: Boolean variable per pair {i,j} meaning the pair is an edge of
H (the complement of G). For every choice of 4 unused vertices U and
every split of the remaining 2r vertices into r-sets A, B, a clause
requires at least one H-edge between A and B. A cardinality constraint
bounds |E(H)| <= m; optionally a degree cap is added (valid because
e(H-v) >= m'(r) forces deg(v) <= m - m'(r)).

Requires python-sat:  pip install python-sat
Usage: python3 search_sat.py R M DEGCAP [cadical|glucose]
Witnesses found: (r,m,degcap,solver) = (3,15,0,cadical), (4,17,0,cadical),
(5,18,0,cadical), (6,20,4,glucose). See logs/search.log.
"""
import itertools
import sys
import time

from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195, Glucose3


def main():
    r, m, degcap = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    solver_name = sys.argv[4] if len(sys.argv) > 4 else "cadical"
    n = 2 * r + 4
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    ei = {e: k + 1 for k, e in enumerate(edges)}
    clauses = []
    for U in itertools.combinations(range(n), 4):
        rest = [v for v in range(n) if v not in U]
        for A0 in itertools.combinations(rest[1:], r - 1):
            A = (rest[0],) + A0
            B = tuple(v for v in rest if v not in A)
            clauses.append([ei[(min(a, b), max(a, b))] for a in A for b in B])
    top = len(edges)
    card = CardEnc.atmost(lits=list(range(1, top + 1)), bound=m,
                          top_id=top, encoding=EncType.seqcounter)
    clauses += card.clauses
    top = card.nv
    if degcap > 0:
        for v in range(n):
            lits = [ei[(min(v, u), max(v, u))] for u in range(n) if u != v]
            c = CardEnc.atmost(lits=lits, bound=degcap, top_id=top,
                               encoding=EncType.seqcounter)
            clauses += c.clauses
            top = c.nv
    print(f"r={r} n={n} m<={m} deg<={degcap} vars={top} clauses={len(clauses)}")
    solver_cls = Cadical195 if solver_name == "cadical" else Glucose3
    t = time.time()
    with solver_cls(bootstrap_with=clauses) as s:
        sat = s.solve()
        print("sat", sat, "time", round(time.time() - t, 3))
        print(s.accum_stats())
        if sat:
            model = set(s.get_model())
            H = [edges[i] for i in range(len(edges)) if i + 1 in model]
            print("H", len(H), H)


if __name__ == "__main__":
    main()
