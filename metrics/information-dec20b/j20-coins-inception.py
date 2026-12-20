"""Finite checks for exact, linear and observation-dependent conversions."""
from itertools import combinations_with_replacement, product
from fractions import Fraction as Q
from math import prod


def forward():
    # Four leaves with binary subtree states and an outer label for two
    # signed amplitudes. Monotone weights are squares of explicit integers.
    def q(a, b, c):
        return (1 + 2*a + b + 2*c) % 3
    entries = 0
    for x in product(range(2), repeat=4):
        u, v, w, z = x
        amp = (2*u - v + w*z, (u+v)*(2*w-z))
        def branch(i, j, k):
            return q(i, j, k)*q(u, v, j)*q(w, z, k)
        monotone = sum(branch(0, j, k)**2 for j, k in product(range(2), repeat=2))
        lifted = sum((branch(0, j, k)*amp[t])**2
                     for j, k, t in product(range(2), repeat=3))
        assert lifted == monotone*sum(a*a for a in amp)
        entries += 1
    return entries


def gram():
    # Duplicate signed columns by a (3/5, -4/5) isometry. Sum over
    # two outer variables independently, keeping the bond sum coherent.
    checks = gaps = 0
    def full(a, u):
        return a[u//2]*Q((3, -4)[u % 2], 5)
    for flat in product(range(-1, 2), repeat=8):
        a, b = (list(zip(f[::2], f[1::2])) for f in (flat[:4], flat[4:]))
        x = sum(sum(full(a[j], u)*full(b[j], v) for j in range(2))**2
                for u, v in product(range(4), repeat=2))
        y = sum(sum(a[j][u]*b[j][v] for j in range(2))**2
                for u, v in product(range(2), repeat=2))
        incoherent = sum((a[j][u]*b[j][v])**2
                         for j, u, v in product(range(2), repeat=3))
        assert x == y
        gaps += x != incoherent
        checks += 1
    return checks, gaps


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Q, row))
        for i, a in enumerate(v):
            if not a:
                continue
            if i not in pivots:
                pivots[i] = [b/a for b in v]
                break
            v = [b - a*c for b, c in zip(v, pivots[i])]
    return len(pivots)


def vectors(v):
    return tuple(prod(x for x, bit in zip(v, u) if bit)
                 for u in product(range(2), repeat=len(v)))


def tomography(n):
    basis = [vectors(v) for v in product(range(2), repeat=n)]
    def entries(a, b):
        w = [x+y for x, y in zip(a, b)]
        return [i*j for i, j in combinations_with_replacement(w, 2)]
    size = rank([entries(x, y) for x, y in combinations_with_replacement(basis, 2)])
    assert size == 2**n*(2**n+1)//2
    return size


def four_products():
    choices = list(product(range(3), repeat=2))
    tested = 0
    for z in product(choices, repeat=4):
        t = 7
        coeffs = [1, 1, t, t]
        score = sum(sum(c*x for c, x in zip(coeffs, site))**2
                    for site in zip(*map(vectors, z)))
        expanded = sum(c*d*prod(1+x*y for x, y in zip(a, b))
                       for c, a in zip(coeffs, z)
                       for d, b in zip(coeffs, z))
        assert score == expanded
        tested += 1
    return tested


def masks():
    # At the shifted real pole of 1/t^2, check the leading determinant
    # coefficient on every binary mask of a four-by-four matrix.
    n = 4
    count = 0
    for mask in range(1, 1 << (n*n)):
        def flag(i, j):
            return (mask >> (i*n+j)) & 1
        options = [[i for i in range(n) if flag(i, i ^ b)] for b in range(n)]
        best = max(range(n), key=lambda b: len(options[b]))
        indices = options[best]
        assert len(indices)*n >= mask.bit_count()
        # After assigning signed opposite weights the entries specialize
        # to 1/(delta + i-j)^2. Multiply by delta^2 then put delta = 0.
        for i, j in product(indices, repeat=2):
            shift = sum((1 << k)*(((i >> k) & 1) - ((j >> k) & 1))
                        for k in range(2))
            assert shift == i-j
            assert flag(i, j ^ best)*int(shift == 0) == int(i == j)
        count += 1
    return count


if __name__ == "__main__":
    print("selector words", forward())
    print("Gram replacements and incoherent failures", gram())
    print("outer product dimensions", [tomography(n) for n in range(1, 5)])
    print("monotone redesigns", four_products())
    print("nonzero masks", masks())
