"""Exact checks for the common singleton profile, interpolation and activation."""

from fractions import Fraction as Q
from math import comb, factorial, prod
from itertools import combinations
from checks import g, power_set, triangles, field_size


def lists(r, mask=None):
    data = range(r)
    copies = list(range(r, 2*r))
    first, second = 2*r, 2*r+1
    fill = set(range(second+1, 3*r))
    if mask is None:
        return ([fill | {first, i} for i in data]
                + [{first, *copies[:-1]}, fill | {second, copies[-1]}])
    active = {i if i in mask else r+i for i in data}
    return ([active] + [fill | {first, i} for i in range(2*r) if i not in active]
            + [fill | {first, second}])


def profile(r):
    k = 3*r
    c = lists(r)
    totals = [sum(i in a for a in c) for i in range(k)]
    assert totals == [1]*(2*r) + [r+1, 1] + [r+1]*(r-2)
    width = field_size(r)
    assert (factorial(r)*(r+2)).bit_length() + width//2 <= width
    words = list(power_set(range(r)))
    marked = {x: x | {2*r, 2*r+1} for x in words}
    assert all(g(len(w & a)) == 0 for w in marked.values() for a in c)
    tables = {}
    for mask in words:
        t = lists(r, mask)
        assert len(t) == r+2 and all(len(a) == r for a in t)
        assert [sum(i in a for a in t) for i in range(k)] == totals
        pairs = triangles(k, t)
        tables[mask] = pairs
        for x, w in marked.items():
            val = r+2 - sum(totals[i] for i in w) + sum(
                pairs[e] for e in combinations(sorted(w), 2))
            assert val == g(len(mask & x)) == sum(g(len(w & a)) for a in t)
    # Recover the entire mask-direction table from constant, singletons and pairs.
    small = [s for s in words if len(s) <= 2]
    for a in words:
        if len(a) <= 2:
            continue
        # Constant, linear, quadratic Newton coefficients collected by evaluation set.
        terms = [(s, (comb(len(a)-1, 2), 2-len(a), 1)[len(s)]) for s in small if s <= a]
        for edge, value in tables[a].items():
            assert value == sum(w*tables[s][edge] for s, w in terms)
    return len(words)**2


def interpolation():
    for d in range(1, 12):
        scale = 3*d + 5
        nodes = [scale*i*i for i in range(1, d+1)]
        def weights(z):
            return [prod((Q(z-y, x-y) for y in nodes if x != y), start=Q(1))
                    for x in nodes]
        w0, w1 = weights(0), weights(1)
        assert all(abs(c) <= 2 for c in w0)
        assert all(abs(c-p) <= Q(4, scale) for c, p in zip(w0, w1))
        for h in range(d):
            assert sum((c-p)*x**h for x, c, p in zip(nodes, w0, w1)) == 0**h - 1
        # Coefficient bound used for the two-variable argument.
        ns = [Q(i*i, d*d) for i in range(d+1)]
        norms = [Q(0)]*(d+1)
        for x in ns:
            p = [Q(1)]
            for y in ns:
                if x == y:
                    continue
                p = [(b-y*a)/(x-y) for a, b in zip(p+[0], [0]+p)]
            for h, b in enumerate(p):
                norms[h] += abs(b)
        assert all(v <= (10*d*d)**h for h, v in enumerate(norms))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Mask and marked word pairs", sum(profile(r) for r in range(3, 8)))
    interpolation()
    print("Exact Lagrange bounds through degree 11 passed")
