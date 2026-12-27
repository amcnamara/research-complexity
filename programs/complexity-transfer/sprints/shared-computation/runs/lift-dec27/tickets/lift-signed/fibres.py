"""Exact tests of the conditioned Index kernel. Standard library only."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def tables(m):
    return [tuple(int(i in s) for i in range(m))
            for s in combinations(range(m), m // 2)]


def one(m):
    h = m // 2
    y = tables(m)
    # Center with integer arithmetic, including the odd m bias.
    signs = [tuple(m * bit - h for bit in b) for b in y]
    assert all(sum(s) == 0 for s in signs)
    assert all(sum(c) == 0 for c in zip(*signs))
    for i, j in product(range(m), repeat=2):
        gram = sum(s[i] * s[j] for s in signs)
        assert gram * (m - 1) == (m * int(i == j) - 1) * len(y) * h * (m - h)
    # A rectangle with projected addresses T can only use tables fixed on T.
    # Test every nonempty T and both orientations, conditional on the bit.
    total = 0
    for bit in (0, 1):
        denom = len(y) * (h if bit else m - h)
        for size in range(1, m + 1):
            for subset in combinations(range(m), size):
                num = size * sum(all(b[i] == bit for i in subset) for b in y)
                assert m * num <= denom
                assert size != 1 or m * num == denom
                total += 1
    return total


def slice_test(m):
    """Two free coordinates. Compare each fibre directly with the biased expansion."""
    h = m // 2
    y = tables(m)
    count = Counter()
    value = Counter()
    for i, j in product(range(m), repeat=2):
        u = (2*i + i*j + 3*j) % 7 - 3
        for b, c in product(y, repeat=2):
            v = (b[0] + 2*b[1]*c[0] + sum(x*t for x, t in zip(b, c))) % 5 - 2
            z = b[i], c[j]
            count[z] += 1
            value[z] += u*v
    # In the basis 1 and z - h/m, each nonconstant factor costs 1
    # after expansion. Coefficients below involve the inverse variance.
    p = Q(h, m)
    q = p*(1-p)
    terms = {}
    for mask in product(range(2), repeat=2):
        terms[mask] = sum(Q(value[z], sum(count.values()))
                          * ((z[0]-p)/q)**mask[0] * ((z[1]-p)/q)**mask[1]
                          for z in count)
    for z in count:
        expected = Q(value[z], count[z])
        assert expected == sum(c * (z[0]-p)**i * (z[1]-p)**j
                               for (i, j), c in terms.items())
    assert len(count) == 4 and (m*comb(m, h))**2 == sum(count.values())
    assert sum(map(abs, terms.values())) <= 3*2
    print("m =", m, "pairs =", sum(count.values()), "mass bound used =",
          sum(map(abs, terms.values())), "of 6")


if __name__ == "__main__":
    print("label tests =", sum(one(m) for m in range(2, 11)))
    for m in range(2, 101):
        p = Q(m//2, m)
        assert ((m-1)*p*(1-p) >= 1) == (m >= 6)
    for m in (6, 7):
        slice_test(m)
