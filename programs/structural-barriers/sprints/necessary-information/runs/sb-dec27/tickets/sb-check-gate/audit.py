"""Small exact challenges for the fixed-column gate review. Standard library only."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

d, L = 8, 67
n = 2*d - 1


def basis(rows):
    """Canonical row basis over the prime field."""
    a = [list(v) for v in rows]
    p = 0
    for j in range(len(a[0]) if a else 0):
        k = next((k for k in range(p, len(a)) if a[k][j] % L), None)
        if k is None:
            continue
        a[p], a[k] = a[k], a[p]
        inv = pow(a[p][j], -1, L)
        a[p] = [x * inv % L for x in a[p]]
        for k, v in enumerate(a):
            if k != p and v[j]:
                a[k] = [(x - v[j]*y) % L for x, y in zip(v, a[p])]
        p += 1
    return tuple(tuple(row) for row in a[:p])


def dual(g, length):
    # Keep the homogeneous degree even for forms divisible by Z.
    pivots = {}
    for v in basis((0,)*j + g + (0,)*(length-len(g)-j)
                   for j in range(length-len(g)+1)):
        pivots[next(k for k in range(length) if v[k])] = v
    return tuple(tuple((-pivots[k][j]) % L if k in pivots else int(j == k)
                       for k in range(length))
                 for j in range(length) if j not in pivots)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y)) % L


def act(T, v):
    return tuple(dot(row, v) for row in T)


def stretch(T, U):
    return basis((*U, *(act(T, v) for v in U)))


def lines():
    yield (1, 0)
    for k in range(L):
        yield (k, 1)


def mask(T):
    # Directly multiply the two forms on all pairs of basis vectors.
    v = {}
    for i, j in product(range(d), repeat=2):
        w = [0]*n
        for k in range(d):
            w[k+d-1-j] += T[i][k]
            w[i+d-1-k] -= T[k][j]
        assert w[d-1] == 0
        v[i, j] = tuple(t % L for t in w)
    return v


def geometry():
    rng = Random(29)
    T = tuple(tuple(rng.randrange(L) for _ in range(d)) for _ in range(d))
    TT = tuple(zip(*T))
    eye = tuple(tuple(int(i == j) for i in range(d)) for j in range(d))
    channel = mask(T)
    assert not basis(mask(eye).values())
    ranks = [len(basis(channel[i, j] for i in range(d) for j in range(t)))
             for t in (0, 1, d)]
    assert ranks[0] == 0 and ranks[1] <= d < ranks[2] == n-1

    # Fix D=Z. Check every degree-one extension, including D times D.
    D = (1, 0)
    BD = stretch(T, dual(D, d))
    (eta,) = dual(D, n)
    center = tuple(int(k == d-1) for k in range(n))
    known = (eta, center)
    directions = set()
    counts = Counter()
    for g in lines():
        E = g + (0,)
        U = dual(E, d)
        BE = stretch(T, U)
        assert len(BE) == len(stretch(TT, tuple(v[::-1] for v in U))) == 4
        pair = dual(E, n)
        assert len(basis((*pair, eta))) == 2
        gen = next(v for v in pair if len(basis((*known, v))) == 3)
        directions.add(basis((*known, gen)))
        # Exhaust representatives up to scaling and central shifts.
        for a in range(L):
            xi = tuple((u + a*v) % L for u, v in zip(gen, eta))
            cols = basis(xi[d-1-j:d-1-j+d] for j in range(d))
            row = basis(tuple(xi[i+d-1-j] for j in range(d)) for i in range(d))
            assert row == basis(v[::-1] for v in cols)
            image = basis(tuple(dot(xi, channel[i, j]) for i in range(d))
                          for j in range(d))
            assert len(image) == 2*len(cols)
            assert image == stretch(T, cols)
            assert basis((*BD, *image)) == BE
            counts[len(cols)] += 1
    assert len(directions) == L+1
    assert counts == {1: L, 2: L**2}
    print("Mask ranks with 0, 1 and d basis columns", ranks)
    print("Extension directions", len(directions), "H ranks", sorted(counts.items()))
    print("Nonzero cosets in their union", len(directions)*(L-1))


def cube():
    # The first message is one bit. Try every map of three bits to a
    # Bernoulli parameter in {0, 1/2, 1}. The second bit is a weighted
    # majority of the table with weights given by the planted law.
    bits = (1, 2, 4)
    masks = range(8)
    members = [[x for x in masks if not x & ~e] for e in masks]
    edges = [(e, [i for i in bits if not e & i]) for e in masks if e != 7]
    count = 0
    worst = best = 0
    for u in product((0, 1, 2), repeat=8):
        first = [0]*8
        second = [0]*8
        advantage = 0
        for e, readers in edges:
            # e is the set of unconstrained bits other than the query.
            # Units are 1/16 for message probabilities and 1/128 for success.
            factor = 8//len(members[e])
            null = factor*sum(u[x] for x in members[e])
            plant = {i: factor*sum(u[x | i] for x in members[e]) for i in readers}
            hits = {}
            for b in (0, 1):
                weights = {i: n if b else 16-n for i, n in plant.items()}
                for i in readers:
                    hits[b, i] = 0
                for v in masks:
                    report = sum(w if v & i else -w for i, w in weights.items()) > 0
                    for i in readers:
                        hits[b, i] += int(report == bool(v & i))
            for i, n1 in plant.items():
                true = n1*hits[1, i] + (16-n1)*hits[0, i]
                base = null*hits[1, i] + (16-null)*hits[0, i]
                change = 8*abs(n1-null)
                assert abs(true-base) <= change
                first[e | i] += change**2
                second[e] += (base-64)**2
                advantage += true-64
        assert max(first) <= 2*128**2 and max(second) <= 128**2//2
        budget = max(x+y for x, y in zip(first, second))
        assert 3*advantage**2 <= 4*budget*12**2
        worst = max(worst, budget)
        best = max(best, advantage)
        count += 1
    print("Encoders", count, "maximum local square sum", Q(worst, 128**2))
    print("Best mean for the tested rule", Q(1, 2) + Q(best, 128*12))


if __name__ == "__main__":
    geometry()
    cube()
