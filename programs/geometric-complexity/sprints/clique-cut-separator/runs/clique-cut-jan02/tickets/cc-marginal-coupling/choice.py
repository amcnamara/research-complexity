"""Exact controls for selectable representatives. No numerical tolerances."""
from collections import defaultdict
from itertools import combinations, permutations, product
from math import prod, factorial
from faces import total, trade, edge, g
from coupling import check


def signs():
    ids = list(combinations(range(12), 10))[::4]
    cols = 0
    for I in ids:
        # Select one from each of the ten pairs. Any common completion
        # outside these pairs may be used, including the specified marker.
        diag = [0]*len(ids)
        for v in product((-1, 1), repeat=10):
            data = dict(zip(I, v))
            for j, J in enumerate(ids):
                diag[j] += prod(v)*prod(data.get(i, 0) for i in J)
        assert diag == [1024*int(I == J) for J in ids]
        cols += len(ids)
    return cols


def parity(v):
    return (-1)**sum(x > y for x, y in combinations(v, 2))


def orders():
    r, d = 7, 4
    ids = [I for I in combinations(range(r), d) if sum(I) % r == 0]
    n = len(ids)
    assert n >= 3
    bits = [int(i % 3 != 0) for i in range(n)]
    z = [0]*n
    masses = defaultdict(int)
    for w in permutations(range(r)):
        u = [parity([w[i] for i in I]) for I in ids]
        p = 2*n + sum(a*b for a, b in zip(bits, u))
        assert p >= n
        for i, a in enumerate(u):
            z[i] += a*p
        for i, j in combinations(range(r), d-2):
            masses[i, j, w[i], w[j]] += p
    assert len(masses) == r*(r-1)*r*(r-1)//2
    assert set(masses.values()) == {2*n*factorial(r-2)}
    assert z == [a*factorial(r) for a in bits]
    return n, len(masses)


def classified(h, fn):
    """Read just the constant, singleton and two-coordinate evaluations."""
    gamma = fn(0)
    if gamma < 0:
        return False
    t = [fn(1 << i) for i in range(h)]
    if any(v not in {0, gamma} for v in t):
        return False
    support = [i for i, v in enumerate(t) if v == 0 and gamma > 0]
    return all(fn((1 << i) | (1 << j)) ==
               gamma*g(int(i in support) + int(j in support))
               for i, j in combinations(range(h), 2))


def columns():
    num = 0
    for h in range(7):
        for z in range(2**h):
            for c in (0, 1, 313):
                assert classified(h, lambda x: c*g((x & z).bit_count()))
                num += 1
        assert not classified(h, lambda x: -1)
        if h >= 2:
            assert not classified(h, lambda x: int(x != 3))
    return num


def replay():
    counts = [0, 0]

    def inspect(grid, Y, wanted):
        # Read the pin back from actual marker-incident entries.
        B = grid.B
        pin = [-1]*grid.m
        terms = [(1, grid.H)]
        for i in range(grid.m):
            for v in (0, 1):
                e = edge(grid.ends[i, v][0], grid.markers[0])
                if abs(Y[e]-grid.H[e]-B**11) <= B**9:
                    assert pin[i] == -1
                    pin[i] = 1-v
                    terms.append((B**11, grid.unit(i, v)))
        rest = total((1, Y), (-1, total(*terms)))
        assert max(map(abs, rest.values()), default=0) <= B**9
        free = [i for i in range(grid.m) if pin[i] == -1]
        scale = grid.r*(grid.r-1)
        mass = 2*sum(rest.values())

        def loss(x):
            a = pin.copy()
            for j, i in enumerate(free):
                a[i] = (x >> j) & 1
            S = grid.cuts[tuple(a)]
            return mass + sum(w*(scale*int(i in S and j in S)
                               -grid.r*((i in S)+(j in S)))
                              for (i, j), w in rest.items())

        assert classified(len(free), loss) == wanted
        counts[int(wanted)] += 1

    check(inspect)
    return counts


def embed(s, Y):
    # Physical edge changes. Positive literal labels 0,...,3s+1.
    # The common markers and fillers lie immediately after those labels.
    k = 3*s
    u, v, a, b, f, h = range(k, k+6)
    scale = s*(s-1)
    M = 2*sum(Y.values())
    weights = [s*sum(z for e, z in Y.items() if i in e) for i in range(k)]
    terms = [(M, trade(a, b, f, h)), (-M, trade(u, b, f, h)),
             (-M, trade(v, b, f, h)), (M, trade(u, v, f, h))]
    for i, w in enumerate(weights):
        terms.extend([(-w, trade(i, a, f, h)), (w, trade(i, u, f, h)),
                      (w, trade(i, v, f, h))])
    for (i, j), val in Y.items():
        terms.append((scale*val, trade(i, j, f, h)))
    delta = total(*terms)
    assert all(sum(val for e, val in delta.items() if i in e) == 0 for i in range(h+1))
    neg = False
    for mask in range(1 << k):
        data = {i for i in range(k) if (mask >> i) & 1}
        W = sum(weights[i] for i in data)
        Z = scale*sum(Y.get(e, 0) for e in combinations(sorted(data), 2))
        for pu, pv in product((0, 1), repeat=2):
            nonzero = {a, b} | data
            if pu:
                nonzero.add(u)
            if pv:
                nonzero.add(v)
            l = pu+pv
            actual = sum(w for (i, j), w in delta.items() if i in nonzero and j in nonzero)
            assert actual == g(l)*M + (l-1)*W + Z
            neg |= actual < 0
    return neg, 1 << (k+2)


if __name__ == "__main__":
    print("pair contrasts, order characters and pins, columns", signs(), orders(), columns())
    # Two-block nonintegral count 5/2 in mass units 1,440.
    # Entry values 1440*(5/2)*(3/2)/(l*(l-1)) and 1440*(5/2)^2/50.
    free = {(i, j): 270 if j < 5 else 60 if i >= 5 else 180
            for i, j in combinations(range(15), 2)}
    cases = [(3, {}, False), (3, {(0, 1): 1}, True), (3, {(0, 1): -1}, True),
             (3, {(0, 1): 2, (0, 2): 2, (1, 2): 2}, False), (5, free, False)]
    size = 0
    for s, y, expected in cases:
        neg, count = embed(s, y)
        assert neg == expected
        size += count
    print("transversal edge readings", size)
    print("negative and positive comparisons", replay())
