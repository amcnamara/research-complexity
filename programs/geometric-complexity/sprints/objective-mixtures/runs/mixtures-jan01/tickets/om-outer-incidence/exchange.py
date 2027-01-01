"""Check the four-label exchange and the active triples in exchange.md."""
from collections import Counter
from itertools import combinations, product

checks = Counter()


def check(r):
    m = r//2
    t = r-m+1
    T = set(range(t))
    pairs = [(t+2*j, t+2*j+1) for j in range(m)]
    U = set(range(t, t+2*m))
    N = list(range(t+2*m, 3*r))
    a, c = 0, 1
    i, j = N[:2]
    triples = [set(p) | {u} for p in pairs for u in U-set(p)]
    covered = {e for V in triples for e in combinations(sorted(V), 2)}
    assert covered == set(combinations(sorted(U), 2))
    checks['covered_pairs'] += len(covered)
    for E in (set(N[2:r]), set(N[-r+2:])):
        assert len(E) == r-2 and {i, j}.isdisjoint(E)
        changes = ((1, E | {i, j}), (1, E | {a, c}),
                   (-1, E | {i, c}), (-1, E | {a, j}))
        for u in range(3*r):
            assert sum(w for w, M in changes if u in M) == 0
        for u, v in combinations(range(3*r), 2):
            value = sum(w for w, M in changes if u in M and v in M)
            expected = int({u, v} in ({i, j}, {a, c}))-int({u, v} in ({i, c}, {a, j}))
            assert value == expected
            checks['pair_changes'] += 1
        if m <= 10:
            for orientation in product(*pairs):
                V = T | set(orientation)
                assert [len(V & M) for _, M in changes] == [0, 2, 1, 1]
                checks['orientations'] += 1


if __name__ == '__main__':
    for size in range(8, 41):
        check(size)
    print(dict(checks))
