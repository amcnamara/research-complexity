"""Exact finite tests of the cut functional and the unrefined rank argument."""
from itertools import combinations, product
from math import comb


def cut_test(a, d):
    n = 1 << a
    assert a < d and 2*d + 1 < n
    edges = [(u, u ^ (1 << j)) for u in range(n) for j in range(a) if not (u >> j & 1)]
    stars = [sum(1 << i for i, e in enumerate(edges) if u in e) for u in range(n)]
    signs = {}
    for side in range(1 << n):
        if 2*side.bit_count() > n:
            continue
        cut = sum(1 << i for i, (u, v) in enumerate(edges) if (side >> u ^ side >> v) & 1)
        assert cut.bit_count() >= side.bit_count()
        if cut.bit_count() <= d:
            assert cut not in signs
            signs[cut] = -1 if side & 1 else 1
    assert signs[0] == 1
    tests = 0
    for j in range(d - a + 1):
        for support in combinations(range(len(edges)), j):
            t = sum(1 << i for i in support)
            for v, star in enumerate(stars):
                assert signs.get(t ^ star, 0) == (-1 if v == 0 else 1)*signs.get(t, 0)
                tests += 1
    return tests


def degree(values, p):
    # Multilinear coefficients by subset inversion.
    a = list(values)
    step = 1
    while step < len(a):
        for j in range(len(a)):
            if step & j:
                a[j] = (a[j] - a[j ^ step]) % p
        step *= 2
    return max((j.bit_count() for j, c in enumerate(a) if c % p), default=-1)


def rank(rows, p):
    basis = {}
    for row in rows:
        v = [x % p for x in row]
        for j in range(len(v)):
            if not v[j]:
                continue
            if j not in basis:
                inv = pow(v[j], -1, p)
                basis[j] = [(x*inv) % p for x in v]
                break
            v = [(x - v[j]*y) % p for x, y in zip(v, basis[j])]
    return len(basis)


def two_labels(p, m):
    # u,v are parities of disjoint pairs. Weight is uniform inside a parity fiber.
    def pair(z):
        return (z & 3).bit_count() % 2, (z >> 2).bit_count() % 2

    w, masks, coeff = [], [[], []], []
    for z in range(16):
        u, v = pair(z)
        a, b = 1-u*v, v
        assert a + u*b == 1
        coeff.append(u)
        masks[0].append(a)
        masks[1].append(b)
        mass = {(0, 0): 1, (0, 1): -1, (1, 1): 1}.get((u, v), 0)
        w.append(mass * pow(4, -1, p) % p)
    assert sum(w) % p == 1 and degree(coeff, p) == 2
    for mask in masks:
        for s in (0, 1, 2, 4, 8):
            assert sum(w[z]*mask[z] for z in range(16) if z & s == s) % p == 0
    h = [(-1)**z.bit_count() * w[z] % p for z in range(16)]
    words = list(product(range(m), repeat=4))
    lifted = [[sum((int(i == j) << k) for k, (i, j) in enumerate(zip(x, y)))
               for y in words] for x in words]

    def measure(table):
        return degree(table, p), rank(([table[z] for z in row] for row in lifted), p)

    base = measure(h)
    cut = [measure([x*y for x, y in zip(h, mask)]) for mask in masks]
    assert base[0] == 4 and base[1] >= (m-1)**4
    assert all(d <= 2 and r <= sum(comb(4, i)*m**i for i in range(3)) for d, r in cut)
    return base, cut


if __name__ == "__main__":
    print("cube cut identities", cut_test(4, 6))
    for prime in (3, 5):
        print("field, (degree, rank) before and after masks", prime, two_labels(prime, 4))
