"""Finite checks of the obstruction to preserving agreement on triples."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def partitions():
    # Uniform choice on seven coordinates, two triples and a singleton.
    n, counts, groups, pairs = 7, Counter(), 0, 0
    for i in range(n):
        rest = set(range(n))-{i}
        for a in combinations(sorted(rest), 3):
            if min(rest) not in a:
                continue
            b = rest-set(a)
            rows = [w for w in product(range(2), repeat=n)
                    if all(sum(w[j] for j in h) % 2 == 0 for h in (a, b))]
            groups += 1
            assert len(rows) == 2**5
            counts.update(rows)
            for j, k in combinations(range(n), 2):
                freq = Counter((w[j], w[k]) for w in rows)
                assert len(freq) == 4 and set(freq.values()) == {8}
                pairs += 1
    for w in product(range(2), repeat=n):
        k = sum(w)
        h = k//2
        assert F(counts[w], 32*groups)*comb(n, k) == F(comb(2, h)*3**h, 32)
    return groups, pairs


def weights():
    tv = []
    for m in [1, 2, 4, 8, 16, 32, 64, 128, 256, 512]:
        n = 3*m+1
        freq = [comb(m, k//2)*3**(k//2) for k in range(n+1)]
        denom = 2*4**m
        assert sum(freq) == denom
        assert sum(c*(2*k-n) for k, c in enumerate(freq)) == 0
        assert sum(c*(2*k-n)**2 for k, c in enumerate(freq)) == n*denom
        tv.append(F(sum(abs((c << m)-comb(n, k)) for k, c in enumerate(freq)), 2**(n+1)))
    assert tv[-1] < F(1, 50)
    return len(tv), float(tv[-1])


def tags():
    # Uniform auxiliary different from x. Common rule for each factor.
    # Test three-label balance on a grid, symbolic cancellation in the note.
    checks = 0
    for d, q in [(4, F(2, 3))] + [(3, F(i, 32)) for i in range(17)]:
        for x in range(d):
            marginal = Counter()
            for u in range(d):
                if x == u:
                    continue
                row = Counter({u: q})
                p = 0 if d == 4 else (F(1, 2)-q)/(1-q)
                row[u] += (1-q)*p
                for z in set(range(d))-{x, u}:
                    row[z] += (1-q)*(1-p)/(d-2)
                assert row[x] == 0 and sum(row.values()) == 1
                assert sorted(row.values()) == (
                    [F(1, 6), F(1, 6), F(2, 3)] if d == 4 else [F(1, 2)]*2)
                for z, pz in row.items():
                    marginal[z] += pz/(d-1)
                checks += 1
            assert set(marginal.values()) == {F(1, d-1)}
            assert marginal[x] == 0
    # 0 < 1/3 - (2/3) log2(4/3) < (1/2) log2(3/2).
    assert F(4, 3)**2 < 2 and 4 < F(4, 3)**4*F(3, 2)**3
    return checks


def tilt():
    # (19/20) log_2 19 - log_2 10 > 7/10.
    assert 19**19 > 2**14 * 10**20
    assert F(2, 3) + F(1, 3072) < F(7, 10)
    # Uniform triple matching costs 2 bits instead of 3.
    for h in range(2):
        support = [a for a in product(range(2), repeat=3) if sum(a)%2 == h]
        score = sum(19**sum(x == z for x, z in zip(a, b))
                    for a, b in product(support, repeat=2))
        assert score > 10**3*len(support)**2
        assert len(support) == 4


if __name__ == "__main__":
    print("Partitions and two-site laws:", partitions())
    print("Binomial controls and final TV:", weights())
    print("Exclusion rules:", tags())
    tilt()
    print("Tilt inequalities passed.")
