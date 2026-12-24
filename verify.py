#!/usr/bin/env python3
"""Independent verifier for Erdős #714, n = 2r+4 cases.

Deliberately uses a different code path from the SAT search: it builds
G = complement of H explicitly and checks, directly from the definition,
every pair of disjoint r-sets A, B for a complete bipartite K_{r,r}
(all cross pairs edges of G). It also checks the averaging arithmetic.

Standard library only. Run: python3 verify.py
"""
import itertools
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def contains_krr(n, r, h_edges):
    """True iff complement of H contains K_{r,r} (direct definition)."""
    h = {tuple(sorted(e)) for e in h_edges}
    # adjacency of G
    g_adj = [set() for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and tuple(sorted((i, j))) not in h:
                g_adj[i].add(j)
    for A in itertools.combinations(range(n), r):
        rest = [v for v in range(n) if v not in A]
        for B in itertools.combinations(rest, r):
            if all(b in g_adj[a] for a in A for b in B):
                return True, (A, B)
    return False, None


def main():
    with open(os.path.join(HERE, "witnesses.json")) as f:
        data = json.load(f)

    # Exact missing-edge counts m'(r) at n = 2r+3 for r = 3..6 are
    # 12, 14, 15, 16 (23 Dec 2026 submission on #714; the reviewer
    # confirmed exactness for r <= 6 by exhaustive search; see README).
    # They agree with r + 4 + ceil(2*sqrt(r+3)) for these r, which is
    # how the values are computed below.
    failures = 0
    for case in data["cases"]:
        r, n = case["r"], case["n"]
        assert n == 2 * r + 4
        edges = [tuple(e) for e in case["H_edges"]]
        assert len(edges) == case["missing_edges"], (r, len(edges))
        assert len({tuple(sorted(e)) for e in edges}) == len(edges)
        assert all(0 <= a < n and 0 <= b < n and a != b for a, b in edges)

        bad, witness = contains_krr(n, r, edges)
        mprime = r + 4 + math.ceil(2 * math.sqrt(r + 3))
        # Averaging: sum_v e(H-v) = (n-2) m and e(H-v) >= m'(r) for all v,
        # so m >= ceil(n * m'(r) / (n-2)).
        m_lower = math.ceil(n * mprime / (n - 2))
        total = n * (n - 1) // 2
        print(f"r={r} n={n}: |E(H)|={len(edges)}, K_r,r in complement: {bad}, "
              f"m'({r})={mprime}, averaging m>={m_lower}, "
              f"ex>={total - len(edges)}")
        if bad:
            print(f"  FAIL: K_{r},{r} on {witness}")
            failures += 1
        if "ex" in case:
            if m_lower != len(edges) or case["ex"] != total - len(edges):
                print("  FAIL: exactness arithmetic mismatch")
                failures += 1
            else:
                print(f"  exact: ex({n}; K_{r},{r}) = {case['ex']}")
        else:
            print(f"  bounds: {total - len(edges)} <= ex({n}; K_{r},{r}) "
                  f"<= {total - m_lower}")

    # Negative controls: these H must be REJECTED (complement has K_{r,r}).
    controls = [
        ("empty H, r=4", 12, 4, []),
        ("matching H, r=4", 12, 4, [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9), (10, 11)]),
        ("empty H, r=3", 10, 3, []),
        ("single edge H, r=5", 14, 5, [(0, 1)]),
    ]
    for name, n, r, edges in controls:
        bad, _ = contains_krr(n, r, edges)
        print(f"control {name}: K_r,r present = {bad} (must be True)")
        if not bad:
            print("  FAIL: negative control not detected")
            failures += 1

    # Positive control: complete H (empty G) must be accepted.
    n, r = 10, 3
    full = [(i, j) for i in range(n) for j in range(i + 1, n)]
    bad, _ = contains_krr(n, r, full)
    print(f"control complete H, r=3: K_r,r present = {bad} (must be False)")
    if bad:
        failures += 1

    if failures:
        print(f"FAILURES: {failures}")
        return 1
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
