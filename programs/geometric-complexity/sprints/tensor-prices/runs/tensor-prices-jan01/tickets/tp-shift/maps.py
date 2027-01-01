"""Exact tests of the two-sided maps for the noncentered threshold case."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def test(weights):
    n = len(weights)
    v = tuple(Q(w, sum(weights)) for w in weights)
    cube = list(product((-1, 1), repeat=n))
    assert all(dot(v, x) != 0 for x in cube)
    winners = [x for x in cube if dot(v, x) > 0]
    assert max(v) < Q(1, 2)
    base = dict.fromkeys(winners, 0)
    for i, w in enumerate(v):
        if not w:
            continue
        # A winning point for which flipping i loses, then reflect the other signs.
        x = next(x for x in winners if x[i] == 1 and dot(v, x) < 2*w)
        y = tuple(z if j == i else -z for j, z in enumerate(x))
        base[x] += w/2
        base[y] += w/2
    assert sum(base.values()) == 1
    assert tuple(sum(base[x]*x[i] for x in winners) for i in range(n)) == v

    def lift(x, mass, factor):
        # Unit atom at x plus a nonnegative measure with mean factor*v/mass.
        assert max(v) <= mass/factor <= 1
        flip = [(factor*w/mass - w)/(1-w) for w in v]
        assert all(0 <= p <= 1 for p in flip)
        row = dict.fromkeys(winners, 0)
        row[x] = 1
        for z, w in base.items():
            if not w:
                continue
            choices = [[(1, 1)] if bit == 1 else [(-1, 1-p), (1, p)]
                       for bit, p in zip(z, flip, strict=True)]
            for cfg in product(*choices):
                dest, probs = zip(*cfg)
                row[dest] += mass * w * prod(probs)
        assert min(row.values()) >= 0 and sum(row.values()) == 1 + mass
        for i in range(n):
            assert sum(row[z]*z[i] for z in winners) == x[i] + factor*v[i]
        return row

    # The signed law for the common row map, including irrelevant bits.
    active = [i for i, w in enumerate(v) if w]
    k = len(active)
    top = [x for x in winners if all(x[i] == 1 for i in active)]
    for y in winners:
        positive = Q(sum(n + y[i] for i in active), n*(k-1))
        negative = Q(sum(n + dot(x, y) for x in top), n*(k-1)*len(top))
        assert positive - negative == 1 and positive <= 3

    for c in (Q(n-2), Q(n)-Q(1, 3)):
        a = Q(1, 128*n)
        h = 2*c*a + a*a*dot(v, v)
        assert h <= 1/max(v)-2
        u, w = {}, {}
        for x in winners:
            u[x] = lift(x, a*(1-dot(v, x)/c), a)
            t = (c+h-a*dot(v, x))/(c*(1+a)+a*a*dot(v, v))
            w[x] = lift(x, t-1, a*t)
        left = {(x, y): sum(zmass*(c+dot(z, y)) for z, zmass in u[x].items())
                for x in winners for y in winners}
        for x in winners:
            for y in winners:
                assert sum(mass*left[x, z] for z, mass in w[y].items()) == c+h+dot(x, y)
    return 2*len(winners)**2


if __name__ == "__main__":
    examples = [(1, 1, 1, 0), (2, 1, 1, 1), (1, 1, 1, 1, 1),
                (4, 2, 1, 1, 1), (50, 49, 2, 0)]
    print("Exact entries of U H V^T:", sum(map(test, examples)))
    # At N=3, c=1 the proposed left increment can vanish in mass
    # while retaining a nonzero moment. The proof uses full rank here.
    assert 1 - dot((Q(1, 3),)*3, (1, 1, 1)) == 0
    # At N=2 the parity table really can lose rank at shift one.
    assert {sum(a != b for a, b in zip(x, y)) for x in [(0, 1), (1, 0)]
            for y in [(0, 0), (1, 1)]} == {1}
