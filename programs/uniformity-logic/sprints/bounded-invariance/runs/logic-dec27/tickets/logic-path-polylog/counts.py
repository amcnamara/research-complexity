"""Support and pattern counts for the candidate, plus direct tuple controls."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import comb


@lru_cache(None)
def patterns(k, d, s):
    """All s variable letters are required. The d constants are optional."""
    if s > k:
        return 0
    if not s:
        return d**k
    return d*patterns(k-1, d, s) + s*patterns(k-1, d+1, s-1)


def budget(k, r, q):
    """Search only on the description. The count includes center and paths."""
    assert k >= 1 and r >= 2 and q >= 2
    h = (r-1).bit_length()+2
    d = 3
    while True:
        c = (r-1)*r**(d-1)
        g = 1+(q*(c+h)+r**d-1).bit_length()
        fixed = 1+sum(range(3, g+5))
        fill = r**d-1-fixed
        cap = (d+k)**k
        if cap <= c-h-5 and 2*cap < r**d and d**k <= fill:
            return d, h, c, g, fill
        d += 1


def count(k, d, m):
    return sum(comb(m, s)*patterns(k, d, s) for s in range(min(m, k)+1))


def exhaustive():
    # Enumerate ordered words, retaining repeated variables and all constants.
    # Delete each possible subset of the five dynamic levels.
    checked = words = 0
    for d in (1, 2, 4):
        for k in range(1, 7):
            levels = range(d, d+5)
            grouped = Counter()
            for row in product(range(d+5), repeat=k):
                support = frozenset(x for x in row if x >= d)
                grouped[support] += 1
                words += 1
            for m in range(6):
                for good in combinations(levels, m):
                    good = frozenset(good)
                    total = 0
                    for s in range(m+1):
                        for tup in combinations(good, s):
                            multiplicity = grouped[frozenset(tup)]
                            assert multiplicity == patterns(k, d, s)
                            total += multiplicity
                    assert total == count(k, d, m) == (d+m)**k
                    checked += 1
    print("ordered words", words, "partial sets of good levels", checked)


def populations():
    sizes = 0
    for k, r, q in product(range(1, 17), range(2, 11), (2, 12, 138, 10**6)):
        d, h, c, g, fill = budget(k, r, q)
        assert 1+sum(range(3, g+5))+fill == r**d-1
        assert (1 << (g-1)) >= q*(c+h)+fill
        for s in range(k+1):
            # Inclusion-exclusion gives an independent pattern formula.
            exact = sum((-1)**i * comb(s, i) * (d+s-i)**k for i in range(s+1))
            assert exact == patterns(k, d, s) <= c-h-5
        n = r**d-1
        for m in range(65):
            if m:
                n += h+(c-h)*r**m+h*(r**m-1)
            b = count(k, d, m)
            assert n+1 == r**(d+m)
            assert b == (d+m)**k <= n-b
            # Subsets lost to a single bad row, including repetitions.
            if m:
                assert b-count(k, d, m-1) == (d+m)**k-(d+m-1)**k > 0
            sizes += 1
    print("population cases", sizes)
    for r, q in [(2, 12), (2, 138), (3, 12), (4, 12)]:
        d, h, c, g, fill = budget(2, r, q)
        print("square r q d h C g fill n b", r, q, d, h, c, g, fill,
              r**(d+2)-1, count(2, d, 2))


if __name__ == "__main__":
    exhaustive()
    populations()
