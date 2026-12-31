"""Prescribed contact identities and exact integer cuts. No price search."""
from collections import Counter
from fractions import Fraction
from functools import reduce
from itertools import product
from math import gcd


def pick(x, y, mode):
    return min(x, y) if mode == 2 else (x, y)[mode]


def masks(d):
    checked = 0
    for mask in product(range(3), repeat=d+1):
        # Three prescribed endpoints x,z,complement(x) with distinct payloads.
        for lift in (1, 2**57):
            for a, c, b in ((0, 1, 3), (1, 2, 0), (2, 0, 1)):
                a, c, b = (Fraction(v, lift) for v in (a, c, b))
                q = pick(c, 2*b, mask[0])
                arms = [pick((1+j)*a, b+j*q, mode)
                        for j, mode in enumerate(mask[1:], 1)]
                if a == 0:
                    assert (sum(arms) == 0) == all(i != 1 for i in mask[1:])
                if b == 0:
                    assert (sum(arms)+q == 0) == all(i != 0 for i in mask)
                if c == 0:
                    assert (q == 0) == (mask[0] != 1)
                checked += 1
    return checked


def folded(d):
    checked = 0
    for a, b, j in product(range(-3, 14), range(-3, 14), range(1, d+1)):
        if not (a <= 2*b or b >= 0):
            continue
        q = min(a, 2*b)
        assert min((1+j)*a, b+j*q) == min(a, b) + j*q
        checked += 1
    return checked


def primitive(row):
    s = next(x for x in row if x != 0)
    g = reduce(gcd, row) * (1 if s > 0 else -1)
    return tuple(x//g for x in row)


def wall_tests(k, d):
    n = k-1
    words = list(product((0, 1), repeat=k))
    small = list(product((0, 1), repeat=n))
    # Constant height and all singletons and pairs. Sign on base columns
    # is immaterial to testing proportionality on a fixed wall.
    H = {x: (1,)+x+tuple(x[i]*x[j] for i in range(n) for j in range(i))
         for x in small}
    edges = [(x, z) for x, z in product(words, repeat=2)
             if 1 < sum(a != b for a, b in zip(x, z)) < n]
    lo = 8*(d+1)**2*len(edges)
    checked = 0
    for t in range(k):
        def drop(x):
            return x[:t]+x[t+1:]
        def fold(x):
            return tuple(i ^ x[t] for i in drop(x))
        for w in small:
            observed = Counter()
            targets = []
            def row(x):
                # Subtract height times H_w to pass to the wall quotient.
                return tuple(a-b for a, b in zip(H[x][1:], H[w][1:]))
            for idx, (x, z) in enumerate(edges, 1):
                u, v = drop(x), drop(z)
                alt = tuple(1-i for i in u)
                b = lo+idx
                assert len({u,v,alt}) == 3
                assert fold(x) == fold(tuple(1-i for i in x))
                assert fold(z) not in {fold(x), tuple(1-i for i in fold(x))}
                a, c, e = row(u), row(alt), row(v)
                observed[primitive(tuple(h-2*b*y for h, y in zip(c, e)))] += 1
                for j in range(1, d+1):
                    for q in (c, tuple(2*b*y for y in e)):
                        r = primitive(tuple((1+j)*s-b*y-j*h
                                            for s, y, h in zip(a, e, q)))
                        observed[r] += 1
                        if alt == w:
                            targets.append(r)
            assert all(observed[r] == 1 for r in targets)
            checked += len(targets)
    return len(edges), checked


if __name__ == "__main__":
    print("endpoint visits", masks(5))
    print("fold identities", folded(12))
    print("ordered pairs, isolated cuts", wall_tests(5, 4))
