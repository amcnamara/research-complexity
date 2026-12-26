"""Exact checks of two-sided empirical bias and exchangeable columns."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def bound(m):
    return F(comb(2*m, m), 2*4**m)


def empirical():
    count = tight = 0
    for m in range(1, 25):
        for d in (4, 8, 16, 24):
            pmfs = [[comb(m, j)*n**j*(d-n)**(m-j) for j in range(m+1)]
                    for n in range(d+1)]
            for (p, x), (q, y) in product(enumerate(pmfs), repeat=2):
                num = sum((i-j)*a*y[j] for i, a in enumerate(x) for j in range(i))
                err = F(num, m*d**(2*m))-F(max(0, p-q), d)
                assert 0 <= err <= bound(m)
                count += 1
                tight += err == bound(m)
                if p == q == d//2:
                    assert err == bound(m)
        assert bound(m)**2 <= F(1, 8*m)
    print("two empirical laws, exact worst bias", count, tight)


def balanced():
    count = weight_tests = 0
    for m in range(1, 25):
        for size in sorted({2*m, 4*m, 8*m, 16*m*m, 64*m*m}):
            probs = [comb(size//2, i)*comb(size//2, m-i) for i in range(m+1)]
            val = F(sum((i-j)*x*probs[j] for i, x in enumerate(probs)
                        for j in range(i)), m*comb(size, m)**2)
            assert bound(m) - F(m*(m-1), size) <= val <= bound(m)
            count += 1

    for m in range(1, 5):
        masks = [set(S) for S in combinations(range(2*m), m)]
        # Histograms for independent uniform balanced subsets in two classes.
        profiles = {w: [sum(w[i] for i in range(m) if i in s) for s in masks]
                    for w in product(range(9), repeat=m) if sum(w) == 8 and
                    list(w) == sorted(w)}
        flat = [len(s & set(range(m))) for s in masks]
        base = sum(max(x-y, 0) for x in flat for y in flat)
        for a, b in product(profiles.values(), repeat=2):
            assert m*sum(max(x-y, 0) for x in a for y in b) >= 8*base
            weight_tests += 1
    print("two balanced populations, weighted comparisons", count, weight_tests)


if __name__ == "__main__":
    empirical()
    balanced()
