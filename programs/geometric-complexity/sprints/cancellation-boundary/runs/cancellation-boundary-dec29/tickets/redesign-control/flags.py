"""Exhaust the small observation changes in flags.md, using integer units."""

from itertools import product

words = list(product((0, 1), repeat=3))
five = [(0, 2), (1, 2), (0, 1), (0, 3), (1, 3), (2, 4), (3, 4)]
six = [(0, 2), (1, 5), (2, 3), (4, 5), (2, 5), (0, 1), (3, 4)]


def fibers(edges):
    groups = {t: [] for t in words}
    for flags in product((0, 1), repeat=len(edges)):
        ends = [v for bit, edge in zip(flags, edges, strict=True) if bit for v in edge]
        if len(ends) == len(set(ends)):
            label = (int(0 in ends), int(1 in ends), flags[-1])
            groups[label].append(tuple(j for j, bit in enumerate(flags) if bit))
    assert all(groups.values())
    return groups


small, bip = fibers(five), fibers(six)


def maxima(group, weights, affine):
    return {y: affine(*y)+max(sum(weights[e] for e in choice) for choice in choices)
            for y, choices in group.items()}


def check5(g):
    # Change exactly one of the first two polarities, exchanging their names
    # if necessary. Third coordinates are unchanged in this orientation.
    for reverse in (False, True):
        f = {(u, v, w): g[(1-v, u, w) if reverse else (u, 1-v, w)]
             for u, v, w in words}
        base = [f[0, 0, w] for w in range(2)]
        U, V, W = [[f[u, v, w]-base[w] for w in range(2)]
                   for (u, v) in ((1, 0), (0, 1), (1, 1))]
        if W[0] >= W[1]:
            break
    H = U[1]+V[0]-W[0]
    assert W[0] >= W[1] and U[1] >= U[0] and V[1] <= V[0] and H >= 0
    weights = (U[1], V[1], W[1], U[0], V[0], H, 0)
    assert maxima(small, weights, lambda u, v, w: base[w]-(1-w)*H) == f


def check6(g):
    b = g[0, 0, 0]
    p = g[1, 0, 0]-b
    q = g[0, 1, 0]-b
    z = g[0, 0, 1]-b
    P = g[1, 0, 1]-b-p-z
    Q = g[0, 1, 1]-b-q-z
    j = g[1, 1, 0]-b-p-q
    h = g[1, 1, 1]-b-p-q-z-P-Q
    c, d = h+P, h+Q
    assert min(j, h, P, Q, h+P+Q-j) >= 0
    weights = (0, 0, c, d, h, j-c-d, 0)
    assert maxima(bip, weights,
                  lambda u, v, w: b-c-d+(p+c)*u+(q+d)*v+(z+c+d-h)*w) == g


def check_tables():
    count = ties = 0
    for c, a, b, d in product(range(-4, 5), repeat=4):
        g = {}
        for i, j, k in words:
            slope = c + a*i + b*j + d*k
            value = max(0, slope) - 2*i + 3*j + k
            g[i ^ (a < 0), j ^ (b < 0), k ^ (d < 0)] = value
            ties += slope == 0
        check5(g)
        check6(g)
        count += 1
    print("signed tables on both graphs", count, "tied bit entries", ties)
    target = {w: -int(0 < sum(w) < 3) for w in words}
    assert maxima(bip, (1, 1, 2, 2, 1, -1, 2), lambda *_: -4) == target
    check5(target)
    check6(target)
    for r in (1, 2, 3):
        for k in range(r+1):
            for z in product(words, repeat=r):
                best = max(sum(target[t] for t in z[:k])
                           - sum(sum(flag != x for flag in t)
                                 for x, t in zip(center, z[k:], strict=True))
                           for center in product((0, 1), repeat=r-k))
                assert best == sum(target[t] for t in z)
    print("all mixtures through three triples")


def check_overshoot():
    # All star labels and independent terminal choices, through two triples.
    count = 0
    for n in (3, 6):
        den = 2**(n+20)
        for z in product((0, 1), repeat=n):
            for observed in product((0, 1), repeat=n-1):
                v = sum((observed[i]-z[i]) * 2**i for i in range(n-1))
                num = den*z[-1]+v
                assert -2**n < num < den+2**n
                assert (num in (0, den)) == (observed == z[:-1])
                count += 1
    print("small overshoot tests", count)


if __name__ == "__main__":
    check_tables()
    check_overshoot()
