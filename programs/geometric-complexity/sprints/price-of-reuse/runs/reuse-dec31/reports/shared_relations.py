"""Exact controls for the shared relations report. Python standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import prod


def frame(d, s):
    return tuple(s*d+i+1 for i in range(d))


def exchange(d, s, r, i):
    base = list(frame(d, s))
    base[r] = frame(d, (s+1) % d)[i]
    return tuple(base)


def point(t, d):
    return tuple(t**i for i in range(d))


def coefficients(nodes, x):
    # V(x) in the basis of the chosen moment-curve columns.
    return {j: prod(Q(x-k, j-k) for k in nodes if k != j) for j in nodes}


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def parity():
    for bit in (0, 1):
        fiber = [x for x in product((0, 1), repeat=3) if sum(x) % 2 == bit]
        assert all(sum(x[k] for x in fiber) == 2 for k in range(3))
        mat = [(1,)+x for x in fiber]
        det = 0
        for p in permutations(range(4)):
            inv = sum(p[i] > p[j] for i, j in combinations(range(4), 2))
            det += (-1)**inv * prod(mat[i][p[i]] for i in range(4))
        assert abs(det) == 2


def exercise(d):
    labels = [frame(d, s) for s in range(d)]
    labels += [exchange(d, s, r, j) for s, r, j in product(range(d), repeat=3)]
    assert len(set(labels)) == len(labels)
    comparisons = 0
    for s, r, j in product(range(d), repeat=3):
        old = frame(d, s)
        new = exchange(d, s, r, j)
        for x in (old[r], 0, -3):
            c, e = coefficients(old, x), coefficients(new, x)
            assert c[old[r]] and e[new[r]]
            for power in range(d):
                assert sum(t**power*w for t, w in c.items()) == x**power
                assert sum(t**power*w for t, w in e.items()) == x**power
                comparisons += 1
        # Compare the marker vectors at this exchange and the old frame.
        assert set(old)-set(new) == {old[r]}
        assert set(new)-set(old) == {new[r]}

    # Use a nonzero label cost, even on a child other than the chosen one.
    cells = 0
    for sigma in labels:
        x = -1
        coeff = coefficients(sigma, x)
        # Every linear combination constant on the tag simplex must
        # match the value on the selected vertex. Test isolating differences.
        pure = sigma
        if sigma not in labels[:d]:
            pure = frame(d, (labels.index(sigma)-d)//(d*d))
        assert len(set(sigma)-set(pure)) <= 1
        for j in set(sigma) & set(pure):
            r = pure.index(j)
            s = (j-1)//d
            other = exchange(d, s, r, 0)
            assert (set(sigma)-set(other)) & set(pure) == {j}
        table = {}
        for y in product((0, 1), repeat=d):
            table[y] = sum(coeff[j]*dot(point(j, d), y) for j in sigma)
            assert table[y] == dot(point(x, d), y)
        # At each selector the signal contribution is local. Every other
        # selector's signal is zero. All common penalties are subtracted.
        for beta in labels:
            p = sum(coeff[j] for j in sigma if j not in beta)
            for a, u in product((0, 1), repeat=2):
                for y, value in table.items():
                    observed = (2*a-1)*((u != a)*value + p) - (2*a-1)*p
                    assert observed == (a-u)*dot(point(x, d), y)
                    cells += 1
    return comparisons, cells


def addresses():
    d = 64
    ell = d.bit_length()-1
    assert d >= 3*(3*ell+1)
    # Each tag has the same number of masks, half in each orientation.
    counts = Counter()
    total = 0
    for s in range(d):
        base = frame(d, s)
        for j in base:
            counts[j] += 2*d*d
        total += 2*d*d
        for r, j in product(range(d), repeat=2):
            counts[base[r]] -= 1
            counts[frame(d, (s+1) % d)[j]] += 1
    assert set(counts.values()) == {total//d}
    assert len(counts) == d*d
    return total


if __name__ == "__main__":
    parity()
    for size in (3, 4):
        print(size, "moment rows and word cells", exercise(size))
    print("addresses at d=64", addresses())
