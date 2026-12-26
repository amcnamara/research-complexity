"""Finite checks for conditioning, short certificates and the locality cutoff."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial, fsum, log, perm


def marginals():
    checks = 0
    for n in range(3, 8):
        all_pi = list(permutations(range(n)))
        families = [
            all_pi,
            all_pi[:1],
            [p for p in all_pi if p[0] == 0],
            [p for p in all_pi if p[0] + p[1] < n],
            [p for p in all_pi if all(i != x for i, x in enumerate(p))],
            [p for p in all_pi if sum(p[i] > p[j] for i, j in
                                      combinations(range(n), 2)) % 2 == 0],
        ]
        for family in families:
            a = len(family)
            for r in range(1, min(3, n - 1) + 1):
                kl, tv = [], []
                b = perm(n, r)
                for rows in combinations(range(n), r):
                    counts = Counter(tuple(p[i] for i in rows) for p in family)
                    kl.append(fsum((v/a)*log(v*b/a) for v in counts.values()))
                    tv.append(sum(max(0, v*b-a) for v in counts.values()) / (a*b))
                mean = fsum(kl)/len(kl)
                assert 2*(fsum(tv)/len(tv))**2 <= mean + 1e-12
                for m in range(r, n + 1):
                    rhs = (r/m)*(log(len(all_pi)/a) + log(n**m/perm(n, m)))
                    assert mean <= rhs + 1e-12
                    checks += 1
        # For a fixed U the lifted distribution is uniform over the
        # unmatched row, the column set and the partial matching.
        for k in range(2, min(n, 4) + 1):
            data = Counter()
            for p in all_pi:
                for hole in range(k):
                    q = tuple((i, p[i]) for i in range(k) if i != hole)
                    v = tuple(sorted(x for _, x in q))
                    data[v, hole, q] += 1
            assert len(data) == k*perm(n, k-1)
            assert set(data.values()) == {factorial(n-k+1)}
    return checks


def rectangle_test():
    # Ordered oracle values are sufficient at the negative, even when the
    # positive uses a strict subset of all its forced ones.
    checks = 0
    for e in range(1, 4):
        masks = range(1 << e)
        y = list(masks)
        for f in range(1 << len(y)):
            def accept(t):
                return (f >> t) & 1
            if any(accept(a) > accept(a | b) for a, b in product(y, repeat=2)):
                continue
            for forced, zeros, trace in product(y, repeat=3):
                if trace | forced != forced:
                    continue
                if not accept((1 << e) - 1 - zeros) and accept(trace):
                    assert forced & zeros
                checks += 1
    return checks


def sharpness():
    # Cyclic translates of a fixed interval give exactly the prescribed
    # one-sided fractions on either shore, also for unequal test counts.
    checked = 0
    for a, b in product(range(2, 24), repeat=2):
        for t in (Fraction(2, 3), Fraction(3, 4), Fraction(1)):
            gamma = 2*t - 1
            for m in (a, b):
                r = -(-gamma.numerator*m // gamma.denominator)
                hits = [sum((x-i) % m < r for i in range(m)) for x in range(m)]
                assert all((1 + Fraction(v, m))/2 >= t for v in hits)
                assert gamma <= Fraction(r, m) < gamma + Fraction(1, m)
                checked += 1
    return checked


if __name__ == "__main__":
    print("entropy bounds", marginals())
    print("oracle cases", rectangle_test())
    print("rounding cases", sharpness())
