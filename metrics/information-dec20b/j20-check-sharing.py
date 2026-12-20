"""Adverse tests for the type LP. Python 3.13, standard library."""
from fractions import Fraction as F
from itertools import product
from math import comb


def check_aliases(d, modulus):
    """Every full-lattice frequency has an observable two-position face."""
    sets = [s for s in range(1 << d) if s.bit_count() >= 2]
    faces = []
    for pair in sets:
        if pair.bit_count() != 2:
            continue
        for outside in range(1 << d):
            if pair & outside:
                continue
            faces.append([i for i, s in enumerate(sets)
                          if s & pair == pair and s | (outside | pair) == outside | pair])
    count = 0
    for theta in product(range(modulus), repeat=len(sets)):
        if not any(theta):
            continue
        dist = lambda z: min(z % modulus, (-z) % modulus)
        mixed = max(dist(sum(theta[i] for i in f)) for f in faces)
        assert mixed > 0 and (1 << (d - 2)) * mixed >= max(map(dist, theta))
        count += 1
    print("alias check", d, modulus, count)


def check_balanced(n):
    """Count intersections of three independent uniformly balanced strings."""
    m = n // 2
    rows = comb(n, m)
    counts = [rows * sum(comb(m, i)**2 * comb(i, k) * comb(n-i, m-k)
                         for i in range(k, m+1)) for k in range(m+1)]
    total = rows**3
    assert sum(counts) == total
    bias = sum((-1)**k * c for k, c in enumerate(counts))
    assert bias % 2 == 0
    # Target and displayed LP column agree on every k. Only the column fixes margins.
    mass = sum(F(c*c, total * comb(n, k) * 7**(n-k)) for k, c in enumerate(counts))
    assert 0 < mass < F(1, 4)
    print("n, parity bias, word TV at identical k histogram", n,
          float(F(bias, total)), float(1-mass))


def check_hidden_dependence(length):
    """Even dot product has small deficit and complete alias if independence is lost."""
    size = 1 << length
    row = [sum((x & y).bit_count() % 2 == 0 for y in range(size)) for x in range(size)]
    assert row == [size] + [size//2] * (size-1)
    assert 2 * sum(row) > size**2 and max(row) * size < 2 * sum(row)
    # Under independent draws with the same marginals, a nonzero x
    # has a unique contribution from the excess mass at y=0.
    bias = F(row[0], sum(row)) + F(sum(row[1:]) * size, 2 * sum(row)**2)
    assert bias == F(3*size+1, (size+1)**2)
    print("coupled vs independent parity bias", length, 1, bias)


if __name__ == "__main__":
    check_aliases(3, 8)
    check_aliases(4, 2)
    for n in (8, 16, 32, 64, 128):
        check_balanced(n)
    check_hidden_dependence(8)
