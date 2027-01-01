"""Exact controls on the direct mixture simplex. No comparison graph is evaluated."""
from itertools import combinations, product
from math import comb


def dot(u, v):
    return sum(a*b for a, b in zip(u, v, strict=True))


def loss(s, t, j):
    return t*(1-s)+(s-t)*j+j*(j-1)//2


def box():
    # The upper and lower tests at -e3 and minus all ones use the first side.
    labels = range(6)
    pairs = list(combinations(labels, 2))
    unit = [tuple(int(i == j) for i in range(15)) for j in range(15)]
    ones = (1,)*15
    raw = unit + [tuple(a+b for a, b in zip(i, j)) for i, j in combinations(unit, 2)]
    raw += [ones, (2, 1)+(1,)*13, (1, 2)+(1,)*13]
    raw += [(m, m, 1)+(0,)*12 for m in (10**4, 10**40, 10**80)]
    # All rows divided by sum(w). The column formula processes even some
    # endpoint sums which are redundant in the vertex list.
    words = []
    for s, t, *v in product(range(2), repeat=8):
        g = tuple(loss(s, t, v[i]+v[j]) for i, j in pairs)
        assert min(g) >= 0 and max(g) <= 3
        words.append(g)
    assert unit[2] in words
    probes = [unit[2], ones, (0,)*15, unit[0], unit[1]]
    total = tied = strict = 0
    for w in raw:
        delta = w[0]-w[1]
        h = max(0, delta)
        c = w + (max(-delta, 0), h)
        assert dot(w, ones)+h >= sum(w)
        if w in raw[-3:]:
            assert h == 0 and dot(w, unit[2]) == 1
        for u, side in product(probes, (0, 1)):
            z = tuple(-x+side*(a-b) for x, a, b in zip(u, unit[0], unit[1]))
            gap = h-dot(w, z)
            assert gap >= 0
            for g in words:
                f = tuple(x+3*y for x, y in zip(g, u)) + (3*side, 3*(1-side))
                assert dot(c, f) == dot(w, g)+3*gap
                total += 1
                tied += gap == 0
                strict += gap > 0
    for u in (unit[2], ones):
        assert -3*u[2]-unit[2][2] < -3
    print("box", len(raw), "prices", total, "entries", tied, "ties", strict, "strict")


def mod_rank(rows):
    # A modular lower bound. The explicit orthogonal vector supplies the upper bound.
    p = 1000003
    pivots = {}
    for row in rows:
        v = list(row)
        for i in range(len(v)):
            a = v[i] % p
            if not a:
                continue
            if i not in pivots:
                c = pow(a, -1, p)
                pivots[i] = [(x*c) % p for x in v]
                break
            v = [(x-a*y) % p for x, y in zip(v, pivots[i])]
    return len(pivots)


def layer(r):
    k = 3*r
    scale = r*(r-1)
    pairs = list(combinations(range(k), 2))
    masks = [set(a) for a in combinations(range(k), r)]
    vectors = [tuple(int(i in a and j in a) for i, j in pairs) for a in masks]
    d = len(pairs)
    assert mod_rank(vectors) == d
    counts = []
    for size in range(2, r+1):
        V = set(range(size))
        b = [2-r*((i in V)+(j in V))+scale*(i in V and j in V) for i, j in pairs]
        tight = []
        for a, y in zip(masks, vectors):
            j = len(a & V)
            assert dot(y, b) == scale*loss(0, 1, j) >= 0
            if j in (1, 2):
                tight.append(y)
        assert mod_rank(tight) == d-1 and any(b)
        counts.append(len(tight))
    print("r", r, "tight ranks", d-1, "mask counts by size", counts)


def shared():
    # A direct finite fixture with a changing optimizer, two hinge branches
    # and three word segments. Test all sums, even nonvertices.
    r = 3
    words = ({0, 1}, {2, 3}, {0, 2, 4})
    masks = [set(a) for a in combinations(range(9), r)]
    pure = [tuple(loss(0, 1, len(a & V)) for V in words) +
            (int(5 in a)-int(6 in a),) for a in masks]
    assert min(min(t[:3]) for t in pure) >= 0
    base = pure[masks.index({0, 2, 7})]
    assert base == (0, 0, 0, 0)
    test = pure[:]
    # Numerators for differences from a common tie at arbitrary small gaps.
    for w in pure:
        for m in (2, 10**25, 10**70):
            test.append(tuple(x+(m-1)*y for x, y in zip(w, base)))
    M, tau = 3, 14
    count = ties = 0
    for row in test:
        g, t = row[:3], row[3]
        for side in (0, 1):
            hinge = max(0, t)-side*t
            for chosen in product((0, 1), repeat=3):
                U = dot(chosen, g)
                T = U+hinge
                # A = tau T + U. Simultaneous forward operation with dilation 2.
                assert sum(v*(2*T+x) for v, x in zip(chosen, g))+(tau-2*sum(chosen))*T == tau*T+U
                # M times the lifted point slack. All segment coefficients in bounds.
                for i in range(4):  # i=3 is the zero word
                    coeff = tuple((M-1)*v+int(i == j) for j, v in enumerate(chosen))
                    assert min(coeff) >= 0 and max(coeff) <= M
                    paid = tau*T+U+dot(coeff, g)+M*hinge
                    assert paid == (tau+M)*T+(g+(0,))[i]
                    count += 1
                    ties += T == 0
    print("common-face identities", count, "entries", ties, "ties")


if __name__ == "__main__":
    box()
    for size in (3, 4, 5):
        layer(size)
    shared()
