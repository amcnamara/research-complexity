"""Exact checks for pooled count replacement, including an incorrect allocation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb


def binomial(n, a, b):
    return [comb(n, i)*a**i*(b-a)**(n-i) for i in range(n+1)]


def transport(n, m, a, b, c, d):
    x = binomial(n, a, b)
    y = binomial(m, c, d)
    u = F(n*a*(b-a), b*b)
    v = F(m*c*(d-c), d*d)
    alpha = u/(u+v)
    delta = {k: round(alpha*k) for k in range(-m-n, m+n+1)}
    assert all(delta[-k] == -z and abs(z-alpha*k) <= F(1, 2)
               for k, z in delta.items())
    total = Counter()
    for i, j in product(range(n+1), range(m+1)):
        total[i+j] += x[i]*y[j]
    den = sum(x)*sum(y)
    assert sum(total.values()) == den
    paired = Counter()
    naive = Counter()
    for i, j in product(range(n+1), range(m+1)):
        for request, weight in total.items():
            k = request-i-j
            mass = x[i]*y[j]*weight
            # A hypothetical signed table is allowed if entries leave the support.
            # Both changed tables have the desired observation total.
            paired[i+delta[k], j+k-delta[k]] += mass
            naive[i+k, j] += mass
    assert sum(paired.values()) == sum(naive.values()) == den**2

    def error(counts):
        overlap = sum(min(x[i]*y[j]*den, counts[i, j])
                      for i, j in product(range(n+1), range(m+1)))
        return 1-F(overlap, den**2)

    return error(paired), error(naive)


def exchange():
    # Uniform pilot inside each of two held input classes. Given old counts and
    # pilot success each corrected word with new counts must be equally likely.
    count = 0
    for n in range(2, 7):
        for old, new, k in product(range(n+1), range(n+1), range(1, n+1)):
            hits = Counter()
            for ones in combinations(range(n), old):
                for pilot in combinations(range(n), k):
                    rem = set(ones)-set(pilot)
                    target = new-len(rem)
                    if 0 <= target <= k:
                        for change in combinations(pilot, target):
                            hits[tuple(sorted(rem.union(change)))] += F(1, comb(k, target))
            if hits:
                assert len(hits) == comb(n, new) and len(set(hits.values())) == 1
                count += 1
    return count


def common_order():
    cells = Counter()
    for order in permutations(range(6)):
        a = tuple(sorted(i for i in order[:5] if i < 2))
        b = tuple(sorted(i for i in order[:3] if i >= 2))
        cells[a, b] += 1
    shapes = {}
    for (a, b), freq in cells.items():
        sizes = len(a), len(b)
        assert freq == shapes.setdefault(sizes, freq)
    for i, j in shapes:
        assert sum(len(a) == i and len(b) == j for a, b in cells) == comb(2, i)*comb(4, j)
    return len(cells)


if __name__ == "__main__":
    print("conditional exchangeability", exchange(), "common-order selections", common_order())
    for n in (8, 16, 32, 64):
        good, bad = transport(n, n, 1, 2, 1, 2)
        assert good < bad
        print("fair", n, float(good), float(bad))
    for n in (12, 24, 48):
        good, bad = transport(n, n//2, 1, 3, 1, 2)
        assert good < bad
        print("unequal", n, float(good), float(bad))
    # Support-disconnected deterministic second row stays unchanged.
    assert transport(8, 3, 1, 3, 1, 1) == (0, 0)
