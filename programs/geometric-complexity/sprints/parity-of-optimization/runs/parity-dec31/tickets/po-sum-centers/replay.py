"""Exact signed-face tests. No target value or maximizing word is computed.

Use a two-block fixture with all eight normalized signs. The fixture consists
only of equality measurements of the four annihilator forms per sign.
Track the chosen slope and whether the complete exposed face is nonsingleton.
"""
from itertools import combinations, product
from math import gcd
from operator import add, sub

B, T, D = 4, 2, 9  # last position is a spare
I = list(range(B))
EDGES = list(combinations(I, 2))
COORD = [()] + [(i,) for i in range(D)] + list(combinations(range(D), 2))
N = len(COORD)
E = COORD.index((0, 1))
SIGNS = [(1,) + u for u in product((-1, 1), repeat=B - 1)]
ZERO = (0,) * N
K = 100 * (D + 1) ** 4


def rank(rows):
    pivots = {}
    for z in rows:
        while any(z):
            j = next(i for i, a in enumerate(z) if a)
            if j not in pivots:
                pivots[j] = z
                break
            q = pivots[j]
            a = [q[j] * x - z[j] * y for x, y in zip(z, q)]
            g = gcd(*a) or 1
            z = tuple(x // g for x in a)
    return len(pivots)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def annihilator(s):
    """Columns constant, theta_0, theta_1, theta_0 theta_1, scaled by four."""
    rows = [[0] * N for _ in range(4)]
    rows[0][0] = 4
    for k, fields in enumerate(COORD[1:], 1):
        if D - 1 in fields:
            continue
        i = fields[0]
        q, a = divmod(i, B)
        if len(fields) == 1:
            rows[0][k], rows[1 + q][k] = -2, -2 * s[a]
        else:
            r, b = divmod(fields[1], B)
            rows[0][k] = -1
            rows[q + 1][k] -= s[a]
            rows[r + 1][k] -= s[b]
            rows[0 if q == r else 3][k] -= s[a] * s[b]
    return [tuple(z) for z in rows]


TABLE = {s: annihilator(s) for s in SIGNS}
CUTS = [{j for j in range(B) if mask >> j & 1}
        for mask in range(1, 1 << (B - 1))]


def crossing(cut, e):
    return (e[0] in cut) != (e[1] in cut)


def tests():
    star = {e: int(0 in e) for e in EDGES}
    yield "star", star
    yield "reverse", {**star, (0, 1): -1, (1, 2): 1, (1, 3): 1}
    for tree in combinations(EDGES, B - 1):
        if all(any(crossing(c, e) for e in tree) for c in CUTS):
            yield "tree", {e: B * B if e in tree else -1 for e in EDGES}


def price(s, weights):
    """Every nonempty proper cut loses. Perturb tangentially by integer digits."""
    assert all(sum(weights[e] for e in EDGES if crossing(c, e)) >= 1 for c in CUTS)
    w = [0] * N
    for q in range(T):
        for (i, j), a in weights.items():
            if q:
                a = int(i == 0)
            x, y = q * B + i, q * B + j
            f = a * s[i] * s[j]
            w[COORD.index((x, y))] += 2 * f
            w[COORD.index((x,))] -= f
            w[COORD.index((y,))] -= f
            w[0] += a * int(s[i] != s[j])
    w[COORD.index((D - 1,))] = -1
    assert all(dot(z, w) == 0 for z in TABLE[s])

    pivots = [COORD.index(a) for a in ((), (0,), (B,), (0, B))]
    v = [0 if i in pivots else 8 * 128**i for i in range(N)]
    for j, z in reversed(list(zip(pivots, TABLE[s]))):
        v[j], rem = divmod(-dot(z, v), z[j])
        assert rem == 0
    assert all(dot(z, v) == 0 for z in TABLE[s])
    size = 1000 * sum(map(abs, v))
    dense = tuple(size * a + e for a, e in zip(w, v))
    assert all(dense[1:]) and (dense[0] == 0) == (s == (1,) * B)
    assert max(map(abs, dense)) < K * abs(dense[E])
    for (i, j), a in weights.items():
        if a:
            assert (s[i]*s[j]*dense[COORD.index((i, j))] > 0) == (a > 0)
    for u, rows in TABLE.items():
        assert all((dot(z, dense) == 0) == (s == u) for z in rows)
    return tuple(w), dense


# A wire is a value, one coherent reference slope, and a nonflat flag.
# Multiples and lists of sums stand for doubling/addition, never a max.
def plus(x, y):
    return x[0] + y[0], tuple(map(add, x[1], y[1])), x[2] or y[2]


def times(a, x):
    assert a >= 0
    return a*x[0], tuple(a*z for z in x[1]), bool(a and x[2])


nil = (0, ZERO, False)


def total(xs):
    v = nil
    for x in xs:
        v = plus(v, x)
    return v


def maxima(a, b):
    if a[0] != b[0]:
        return a if a[0] > b[0] else b
    return a[0], a[1], a[2] or b[2] or a[1] != b[1]


def gap(a, b):
    return tuple(map(sub, a[1], b[1]))


def sample(w):
    active = set()
    twins = []
    inputs = [(w[k], tuple(int(i == k) for i in range(N)), False) for k in range(N)]

    def measured(a, b):
        left, right = maxima(a, b), maxima(b, a)
        assert left[0] == right[0]
        assert gap(left, right) == (gap(a, b) if a[0] == b[0] else ZERO)
        if left[2]:
            active.add(len(twins))
        twins.append((left, right))
        return left

    def signed_max(x, y):
        a, b = x
        c, d = y
        return measured(plus(a, d), plus(c, b)), plus(b, d)

    # Scan strictly from K |T|, including when another price is forced zero.
    e = times(K, inputs[E])
    h = signed_max((e, nil), (nil, e))
    for x in inputs:
        h = signed_max(h, (x, nil))
        h = signed_max(h, (nil, x))
    assert not active and h[0][0] - h[1][0] == K * abs(w[E])
    for sign in (-1, 1):
        start = len(twins)
        p, q = (times(2, z) for z in h)
        if sign == 1:
            p = plus(p, times(4, e))
        else:
            q = plus(q, times(4, e))
        den = measured(p, q)
        raw = [(measured(plus(x, p), q), den) for x in inputs]
        live = sign * w[E] > 0
        for (a, b), x in zip(raw, inputs):
            assert gap(a, b) == (x[1] if live else ZERO)
        assert not (active & set(range(start, len(twins))))
        checks = []
        for rows in TABLE.values():
            for z in rows:
                def arm(orientation):
                    coeff = [max(0, orientation * k) for k in z]
                    return tuple(total(times(c, x[i]) for c, x in zip(coeff, raw) if c)
                                 for i in (0, 1))
                a, b = arm(1), arm(-1)
                checks.append(signed_max(a, b))
        # All maxima feed a sum twice. Reconverge on both arms of a
        # comparison with identical reference points and inherited face.
        joined = tuple(times(2, total(x[i] for x in checks)) for i in (0, 1))
        last = signed_max(joined, joined)
        assert last[0][2] == live and gap(*twins[-1]) == ZERO
        assert bool(active & set(range(start, len(twins)))) == live
    rows = [gap(*p) for p in twins]
    upper = []
    for k in range(4):  # one fixed matrix on the finite replay
        a, b = (total(times((j+1)**k, p[i]) for j, p in enumerate(twins)) for i in (0, 1))
        assert a[0] == b[0]
        upper.append(gap(a, b))
        assert maxima(a, b)[2]
    assert rank(upper) == rank(rows) == 4
    return active, upper


def controls():
    # Hidden terms give the entire cube of residues with even extreme exponents.
    n = 6
    assert len({tuple(x % 2 for x in z) for z in product(range(3), repeat=n)}) == 2**n
    assert all(sum(a*x for a, x in zip(w, [2 * (a > 0) for a in w])) % 2 == 0
               for w in product((-1, 0, 1), repeat=n))
    # One last maximum, with its first coordinate equal to the positive sum.
    lines = set()
    for w in product((-1, 1), repeat=n):
        tail = tuple(-int(x > 0) for x in w)
        assert dot((1,) + tail, (sum(x for x in w if x > 0),) + w) == 0
        lines.add(tail)
    assert len(lines) == 2**n
    # Four fixed matching incidences from two disjoint 2-by-2 swaps.
    a = (1, 0, 0, 1)
    b = (0, 1, 1, 0)
    z = [u + v for u in (a, b) for v in (a, b)]
    assert tuple(map(add, z[0], z[-1])) == tuple(map(add, z[1], z[2]))
    assert rank([tuple(map(sub, u, z[0])) for u in z]) == 2
    print("controls: 64 hidden residues, 64 lines at one gate, matching rank 2")


def main():
    controls()
    cases = list(tests())
    assert len(cases) == 18
    for s in SIGNS:
        sets, paths = [], []
        for label, c in cases:
            w, dense = price(s, c)
            active, upper = sample(dense)
            assert rank(upper + TABLE[s]) == 4
            if label == "tree":
                paths.append((c[(0, 1)] > 0, active))
            else:
                sets.append(active)
                signs = (1,) + tuple(1 if w[COORD.index((0, j))] > 0 else -1
                                     for j in range(1, B))
                assert (signs == s) == (label == "star")
                assert (signs[1] != s[1]) == (label == "reverse")
        assert not sets[0].intersection(sets[1])
        assert {f for f, _ in paths} == {False, True}
        assert all(not u.intersection(v) for f, u in paths for g, v in paths if f != g)
    print("8 signs x (star, reversed, 16 unique trees), 144 dense integer centers")
    print("disjoint exposed contributors across opposite readings")
    print("one fixed set of four final rows spans each tested signed space")


if __name__ == "__main__":
    main()
