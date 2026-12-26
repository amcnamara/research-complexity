"""Degree classification and matching-load checks without any clique tests."""
from itertools import combinations
from math import comb


def test_guard():
    n, m = 5, 2
    edges = list(combinations(range(n), 2))
    menus = [set(B) for B in combinations(edges, m) if len(set().union(*B)) == 2*m]
    load = 2 * len(menus)//len(edges)
    assert all(sum(e in B for B in menus) == load for e in edges)
    count = fires = hits = 0
    for bits in range(1 << len(edges)):
        present = {e for i, e in enumerate(edges) if bits >> i & 1}
        deg = [sum(i in e for e in present) for i in range(n)]
        for K in (3, 4, 5):
            core = {i for i in range(n) if deg[i] >= K-2}
            holes = {e for e in edges if e not in present and core.issuperset(e)}
            per_word = 0
            for E in menus:
                count += 1
                obs = [sum(i in e for e in present-E) for i in range(n)]
                if K-3 in obs:
                    continue
                observed = {i for i in range(n) if obs[i] >= K-2}
                assert observed == core
                missing = {e for e in edges if e not in E | present and observed.issuperset(e)}
                if len(missing) > n:
                    continue
                fires += 1
                assert len(holes) <= n + m
                if E.intersection(holes):
                    per_word += 1
                    hits += 1
            assert per_word <= load*min(n+m, len(holes))
    assert hits
    print("observations", count, "triggers", fires, "charges", hits)


def test_mean():
    tests = 0
    for L in range(1, 35):
        for f in range(L+1):
            for h in range(1, L+1):
                assert comb(f, h) * L**h <= comb(L, h) * f**h
                tests += 1
    print("all-miss comparisons", tests)


if __name__ == "__main__":
    test_guard()
    test_mean()
