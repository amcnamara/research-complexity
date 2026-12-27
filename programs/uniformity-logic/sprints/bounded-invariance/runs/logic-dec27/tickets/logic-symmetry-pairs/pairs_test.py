"""Direct enumeration for a fixed two-name query on sizes 1, 2, 3.

The query uses a unary P, a binary R, a varying successor T and fixed U.
T and U must be disjoint. At least one x in P must have at least two
incoming R facts and an outgoing T arc in R. Both traversals use the identical P, R and U.
"""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial, prod, comb


def lines(n):
    return [frozenset(zip(w, w[1:])) for w in permutations(range(n))]


def direct(n):
    assert n in (1, 2, 3)
    paths = lines(n)
    cells = list(product(range(n), repeat=2))
    results, witnesses, groups = Counter(), Counter(), Counter()
    supports = 0
    for r_bits in range(1 << (n*n)):
        r = {e for j, e in enumerate(cells) if (r_bits >> j) & 1}
        incoming = Counter(y for _, y in r)
        # Selecting witnesses for one occurrence of the threshold at
        # all vertices instead of using its truth value.
        mult = prod(comb(m, 2) for m in incoming.values() if m >= 2)
        for p_bits in range(1 << n):
            eligible = {x for x in range(n) if (p_bits >> x) & 1 and incoming[x] >= 2}
            for u in paths:
                rev = frozenset((y, x) for x, y in u)
                values = {t: t.isdisjoint(u) and any(x in eligible for x, y in t & r)
                          for t in paths}
                a = sum(values.values())
                assert sum(values[t] != values[v] for t, v in product(paths, repeat=2)) == (
                    2 * a * (len(paths) - a))
                if 0 < a < len(paths):
                    supports += 1
                    groups[a] += 1
                    witnesses[mult] += 2*a*(len(paths)-a)
                for t, v in product(paths, repeat=2):
                    results[len(r), values[t], values[v]] += 1
                    if t == v:
                        assert values[t] == values[v]
                    if t == u:
                        assert not values[t]
                    if t == rev and t != u:
                        assert any(x in eligible for x, y in t & r) == values[t]
    assert sum(results.values()) == 2**(n*n+n) * factorial(n)**3
    return results, supports, groups, witnesses


def unequal(bins):
    return sum(m for (d, a, b), m in bins.items() if a != b)


def weighted(n, bins):
    # True R facts have weight 2/5 and false R facts 3/5.
    return Fraction(sum(m*2**d*3**(n*n-d) for (d, a, b), m in bins.items()
                        if a != b), 5**(n*n))


if __name__ == "__main__":
    for size in (1, 2, 3):
        hist, count, distribution, changed = direct(size)
        print("n, tuples, pairs, supports", size, sum(hist.values()), unequal(hist), count)
        print("true traversal counts among mixed tables", sorted(distribution.items()))
        print("pairs by selection multiplicity", sorted(changed.items()))
        print("with selection", sum(key*value for key, value in changed.items()))
        print("weighted disagreement", weighted(size, hist))
