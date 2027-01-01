"""Exact local tests for both directions of the spread comparison."""
from fractions import Fraction as F
from itertools import combinations, product


def upper_caps():
    n = 0
    for low, high in [(-7, -3), (-3, 1), (0, 0), (2, 9)]:
        for w in range(low, high+1):
            for u in (F(i, 16) for i in range(17)):
                z = min(high*u, w-low*(1-u))
                for bit in [0, 1]:
                    assert 0 <= z-u*w <= (high-low)*abs(bit-u)
                    if u == bit:
                        assert z == bit*w
                    n += 1
    return n


def signed_fields():
    # Actual r=3 readings. Each column difference gives a score spread on pure rows.
    k, r = 9, 3
    pairs = list(combinations(range(k), 2))
    masks = list(combinations(range(k), r))
    vectors = [[int(i in a and j in a) for i, j in pairs] for a in masks]
    basis = {}
    for row in vectors:
        z = list(map(F, row))
        for i, v in basis.items():
            c = z[i]
            z = [a-c*b for a, b in zip(z, v)]
        if any(z):
            i = next(i for i, a in enumerate(z) if a)
            basis[i] = [a/z[i] for a in z]
    assert len(basis) == len(pairs)
    n = 0
    for word in product([0, 1], repeat=k):
        for s, t in product([0, 1], repeat=2):
            vals = [2*t*(1-s) + r*(s-t)*(word[i]+word[j]) +
                    r*(r-1)*word[i]*word[j] for i, j in pairs]
            for a in masks:
                hits = sum(word[i] for i in a)
                exact = t*(1-s)+(s-t)*hits+hits*(hits-1)//2
                assert sum(vals[pairs.index(z)] for z in combinations(a, 2)) == r*(r-1)*exact
                n += 1
    return n


def prefix_checks():
    # Two coordinates and denominator one. Later tiny scales must not
    # be used to pay a violation already visible at an earlier prefix.
    count = later = collapse = 0
    h, radix = 8, 64
    for i in range(1, 10):
        eps = F(1, 2**(5+i))
        for v1 in [(1, 0), (1, 1), (-1, 0), (0, -1)]:
            for v2 in [(0, 0), (0, 1), (0, -1), (1, 0)]:
                if any(a*b for a, b in zip(v1, v2)):
                    continue
                y = [a+eps*b for a, b in zip(v1, v2)]
                for x in product(range(-4, 5), repeat=2):
                    loss = sum(a*b for a, b in zip(x, y))
                    if loss >= 0:
                        continue
                    first = sum(a*b for a, b in zip(x, v1)) != 0
                    scale = 1 if first else eps
                    encoded = [radix*a+(0 if first else b) for a, b in zip(v1, v2)]
                    assert sum(a*b for a, b in zip(x, encoded)) < 0
                    assert -loss <= h*scale
                    collapse += v2 == (0, 0)
                    later += not first
                    count += 1
    assert later and collapse
    return count, later, collapse


def gap_bound():
    n = 0
    for scale, delta, a, b in product([F(1), F(1, 1024)], [F(1), F(1, 16)], [1, 3], [2, 4]):
        tight = delta*scale/(b+delta*a)
        for gap in [tight, 2*tight, scale/a, 2*scale/a]:
            omega = max(0, scale-a*gap)
            assert delta*omega <= b*gap
            assert -scale + (a+b)*gap/delta >= 0
            n += 1
    return n


if __name__ == "__main__":
    print("caps", upper_caps(), "signed readings", signed_fields())
    print("prefixes, later, collapsed", *prefix_checks(), "gap bounds", gap_bound())
