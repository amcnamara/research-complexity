"""Finite checks of lift.md. The general size and graph arguments are on paper."""

from fractions import Fraction
from itertools import combinations, product
from random import Random


def projections(n):
    """Implement the color graph implicitly at the full parameter size."""
    m = 256*(n+1)
    size = m*m
    step = [160*n+i for i in range(1, n+1)]
    shifts = {j*d: i for i, d in enumerate(step) for j in range(1, 161)}
    assert len(shifts) == n*160
    assert size*(Fraction(1, 15)-Fraction(5, 161)) > 805*n+2*(n+1)*(320*n+1)

    def conflict(u, v):
        # Use a degree-four graph overlapping the candidate color edges.
        # Each vertex has up to two neighbors at each of two distances.
        return abs(v-u) in (1, step[0])

    def edge(u, v):
        return None if conflict(u, v) else shifts.get(abs(v-u))

    def choose(inside):
        assert inside(0) and inside(1)
        endpoints = [0, 1]
        for i, d in enumerate(step):
            def legal(v):
                return inside(v) and v not in endpoints and all(
                    edge(v, w) is None for w in endpoints)
            for v in range(size):
                if legal(v):
                    u = next((v+j*d for j in range(1, 161)
                              if v+j*d < size and edge(v, v+j*d) == i
                              and legal(v+j*d)), None)
                    if u is not None:
                        endpoints.extend([v, u])
                        break
            else:
                raise AssertionError('no legal pair')
        found = {(u, v, edge(u, v)) for u, v in combinations(endpoints, 2)
                 if edge(u, v) is not None}
        assert found == {(endpoints[2+2*i], endpoints[3+2*i], i) for i in range(n)}
        return endpoints

    rng = Random(n)
    for support in (lambda v: v == 1 or v % 15 == 0,
                    lambda v: v <= size//15,
                    lambda v: v in (0, 1) or (31*v+5) % 97 <= 7):
        endpoints = choose(support)
        for x in (range(1 << n) if n <= 7 else
                  [rng.getrandbits(n) for _ in range(50)]):
            on = {0, 1}
            for i in range(n):
                if (x >> i) & 1:
                    on.update(endpoints[2+2*i:4+2*i])
            assert len(on) < size and conflict(0, 1)
            y = {edge(u, v) for u, v in combinations(on, 2)} - {None}
            assert sum(1 << i for i in y) == x
    print('colors', n, 'vertices', size, 'tested three supports')


def selectors():
    # C and D range over all increasing unary responses.
    count = 0
    for p, q, g, h in product((0, 1), repeat=4):
        for c, d in product(((0, 0), (0, 1), (1, 1)), repeat=2):
            z = not ((p and g) or (q and h))
            assert ((p and q) or (p and c[z]) or (q and d[z])) == (
                (p and q) or (p and c[not g]) or (q and d[not h]))
            count += 1
    print('shared responses', count)


def cuts():
    """Enumerate even overlapping members and unions on a small grid."""
    full = (1 << 6)-1
    graph = [(i, j) for i, j in combinations(range(6), 2) if
             j-i == 3 or (j-i == 1 and i//3 == j//3)]

    def adjacent(a):
        return sum(1 << i for i in range(6) if any(
            ((u == i and (a >> v) & 1) or (v == i and (a >> u) & 1))
            for u, v in graph))

    nb = [adjacent(s) for s in range(full+1)]
    indep = [s for s in range(full+1) if not nb[s] & s]
    maximal = [s for s in indep if s | nb[s] == full]
    count = repeats = 0
    for U, W in product(range(full+1), repeat=2):
        if nb[U] & W:
            continue
        for member in maximal:
            if member & ~(U | W):
                continue
            Z = full ^ (U | W)
            for L in range(full+1):
                if L & ~(member & U) or (member & ~L) & ~W:
                    continue
                T = L | nb[L]
                if not 2 <= T.bit_count() <= 4:
                    continue
                for i, j in graph:
                    if ((T >> i) ^ (T >> j)) & 1:
                        assert ((Z >> i) | (Z >> j)) & 1
                count += 1
                repeats += bool(L & W)
    assert count > repeats > 0
    for Z in range(full+1):
        avoid = sum(not s & Z for s in indep)
        assert Fraction(avoid, len(indep)) <= Fraction(16, 17)**Z.bit_count()
    print('balanced cuts', count, 'with overlapping sides', repeats)


if __name__ == '__main__':
    selectors()
    cuts()
    for colors in (1, 3, 7, 13, 29):
        projections(colors)
