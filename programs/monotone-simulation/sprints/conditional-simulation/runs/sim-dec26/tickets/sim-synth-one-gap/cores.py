"""Finite checks of degree cuts, first false acceptance and distinct supports."""
from collections import Counter
from itertools import combinations
from math import comb


def graph(s):
    return set(combinations(sorted(s), 2))


def tests():
    rows = 0
    for a in range(20):
        for g in range(7):
            for w in range(a+g+1):
                for d in range(w+1):
                    for threshold in range(1, 22):
                        high = d >= threshold
                        low = w-d + threshold >= a+g+1
                        assert not (high and low)
                        if w == a:
                            assert low == (d < threshold-g)
                        rows += 1
    return rows


def panel(t, ell):
    nodes = set(range(t))
    edges = sorted(graph(nodes))
    h = comb(ell, 2)
    cliques = [graph(s) for s in combinations(range(t), ell)]
    first = len(edges)+1
    seen = Counter()
    for code in range(1 << len(edges)):
        current = {e for i, e in enumerate(edges) if code>>i & 1}
        deg = [sum(v in e for e in current) for v in nodes]
        cand = {v for v in nodes if deg[v] >= ell-1}
        assert (ell-1)*len(cand) <= 2*len(current)
        oracle = sum(q <= current for q in cliques)
        passed = len(graph(cand) & current) >= h
        if passed and not oracle:
            first = min(first, len(current)-h)
        if oracle:
            assert passed
            seen[len(current)] += oracle
        if len(cand) <= ell:
            assert passed == bool(oracle)
    assert first == ell//2
    for u in range(h, len(edges)+1):
        assert seen[u] == comb(t, ell)*comb(len(edges)-h, u-h)
    return 1 << len(edges)


def later():
    rows = 0
    for ell in range(3, 70):
        for s in range(1, ell):
            # A clique on ell+s vertices minus s disjoint edges.
            deg_big, deg_small = ell+s-1, ell+s-2
            assert deg_big > deg_small >= ell-1
            assert ell-s < ell < (ell-s)+2*s
            h = comb(ell, 2)
            D = comb(ell+s, 2)-s-h
            assert D == s*(ell-1)+comb(s, 2)
            for j in range(ell+s+1):
                count = (ell-s)*(deg_big >= j)+2*s*(deg_small >= j)
                assert count != ell
            rows += 1
    return rows


if __name__ == "__main__":
    print("cut rows", tests())
    print("panel rows", sum(panel(t, l) for t in range(4, 7)
                            for l in range(3, t)))
    print("tied examples", later())
