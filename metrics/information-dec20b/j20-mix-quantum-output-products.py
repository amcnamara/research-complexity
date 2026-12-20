"""Ordered tests of the arity lemma. Run with Python 3.13, standard library."""
from itertools import product
from math import comb


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def word(factors):
    v = (1, 0, 0, 1)
    for x in factors:
        v = mul(v, x)
    return v


def add(x, y, scale=1):
    return tuple(a+scale*b for a, b in zip(x, y))


def gate(k, cap, degree):
    # Newton interpolation in the count using at most degree indicator factors.
    return sum(comb(k, i) * sum((-1)**(i-j)*comb(i, j)
                              for j in range(min(cap, i)+1))
               for i in range(degree+1))


n = 8
eye = (1, 0, 0, 1)
zero = (0, 0, 0, 0)
x = [(3, -4, 4, 3), (5, 0, 0, -5)] * (n//2)
# Each true matrix divided by five is orthogonal. Order does matter.
assert mul(*x[:2]) != mul(*x[1::-1])
diff = [(1, 1, 0, 1), (1, 0, -1, -1), zero, (0, -1, 0, 0)] * 2
far = [(8, -1, 0, 7), (-3, 6, 2, 5)] * 4
trials = leaves = naive_failures = 0
for flags in product(range(2), repeat=n):
    m = sum(flags)
    b = [add(a, d if f else u, -1) for a, d, u, f in zip(x, diff, far, flags)]
    assert all((max(map(abs, add(a, y, -1))) <= 1) == f for a, y, f in zip(x, b, flags))
    # Dynamic program expanding only the marks.
    poly = [eye]
    for a, y, f in zip(x, b, flags):
        if f:
            poly = [add(mul(v, y), mul(w, add(a, y, -1)))
                    for v, w in zip(poly+[zero], [zero]+poly)]
        else:
            poly = [mul(v, a) for v in poly]
    assert tuple(map(sum, zip(*poly))) == word(x)
    # Expand all factors. Neither the assignment of indicators on skipped
    # positions nor their true matrices occur in a retained term.
    sums = [[zero]*(m+1) for _ in range(n+1)]
    for s in product(range(2), repeat=n):
        t = sum(i*f for i, f in zip(s, flags))
        term = word([add(a, y, -1) if bit else y for bit, a, y in zip(s, x, b)])
        sums[sum(s)][t] = add(sums[sum(s)][t], term)
        leaves += 1
    expected = zero
    for r in range(m+1):
        expected = add(expected, poly[r])
        cutoff = n-m+r
        full = naive = zero
        for queried in range(cutoff+1):
            for t, term in enumerate(sums[queried]):
                coeff = gate(t, r, m)
                assert coeff == int(t <= r)
                full = add(full, term, coeff)
                naive = add(naive, term)
        assert full == expected
        naive_failures += naive != expected
        trials += 1
assert naive_failures > 0
print("expanded subsets", leaves, "truncated identities", trials,
      "unfiltered failures", naive_failures)
