"""Exercise the simultaneous choice in sharing.md with rational data."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from random import Random

from crossing import folds
from star import construction, edge


def parse(r, y):
    """Recover tags and check the proposed linear guards on a star instance."""
    labels = set(range(3*r))
    bound = r * (1 + 2*r*r)
    big = {e: v for e, v in y.items() if v > bound}
    highest = max(big.values())
    centers = [i for i in labels if sum(i in e and v == highest
                                         for e, v in big.items()) == r]
    c, = centers
    old = {i for i in labels-{c} if y[edge(i, c)] > bound}
    leaves = {i for i in labels-{c} if 0 < y[edge(i, c)] <= bound}
    unused, = labels-old-leaves-{c}
    assert len(old) == r and len(leaves) == 2*r-2
    assert all(not y[edge(i, unused)] for i in labels-{unused})
    x = {i for i in leaves if y[edge(i, c)] % r == r-2}
    weights = {e: Q(y[e], r) for e in combinations(sorted(leaves), 2)}
    assert all(w >= 0 and w.denominator == 1 for w in weights.values())
    mass, t = sum(weights.values()), len(x)
    assert mass <= 2*r*r
    p = Q(2*(r-2), r-1)
    for i in leaves:
        deg = sum(v for e, v in weights.items() if i in e)
        assert y[edge(c, i)] == r*(1+deg)-2*int(i in x)
        assert all(y[edge(a, i)] == r-2 + (r-3)*deg for a in old)
    for a in old:
        assert y[edge(c, a)] == highest
    v = r*len(leaves)-2*t
    h = (r*highest - v*(r-2) - r*mass*(r-3))/(r-1)
    common = ((h+p*t)*comb(r-1, 2) + v*comb(r-2, 2)
              + r*mass*comb(r-3, 2))/comb(r, 2)
    differences = {common-y[e] for e in combinations(sorted(old), 2)}
    lam, = differences
    assert 0 <= lam <= 1 <= h <= 5*r**4
    hits = sum(w > 0 and i in x and j in x for (i, j), w in weights.items())
    return c, old, leaves, x, lam, hits-1


def relabel(r, graph, rng):
    leaves = set(range(r+1, 3*r-1))
    for bits in product((0, 1), repeat=len(leaves)):
        sel = {i for i, b in zip(sorted(leaves), bits) if b}
        y, _, lam = construction(r, graph, sel)
        labels = list(range(3*r))
        rng.shuffle(labels)
        data = {}
        for i, j in combinations(range(3*r), 2):
            # Different offsets per edge, independently of the geometric ordering.
            cancel = rng.getrandbits(120)
            a = y[i, j] + cancel
            data[edge(labels[i], labels[j])] = a - cancel
        c, old, recovered, x, scale, slack = parse(r, data)
        assert c == labels[r] and old == set(labels[:r]) and scale == lam
        assert recovered == {labels[i] for i in leaves}
        assert x == {labels[i] for i in sel}
        assert slack == sum({i, j} <= sel for i, j in set(graph))-1
    return 2**len(leaves)


def split_checks(n):
    count = 0
    for word in product((0, 1), repeat=n):
        t = folds(word)
        for i in range(n):
            w = 2**(n-i-1)
            for orientation in (-1, 1):
                d = 1 + orientation*(2*word[i]-1)
                for link in (0, 1):
                    original = w + t[i+1] + orientation*t[i] - d*link
                    parts = [d*(1-link)]
                    s = 1
                    for j in range(i+1, n):
                        s *= 2*word[j]-1
                        parts.append(d*2**(n-j-1)*(1+s))
                    assert min(parts) >= 0 and sum(parts) == original
                    count += 1
    return count


if __name__ == "__main__":
    rng = Random(17)
    print("permuted selections", sum(relabel(r, g, rng) for r, g in [
        (3, [(4, 5)]*18),
        (4, [(5, 6), (5, 7), (8, 9), (9, 10), (9, 10)]),
        (5, list(combinations(range(6, 14), 2))),
        (5, [])]))
    print("endpoint inequalities", split_checks(9))
