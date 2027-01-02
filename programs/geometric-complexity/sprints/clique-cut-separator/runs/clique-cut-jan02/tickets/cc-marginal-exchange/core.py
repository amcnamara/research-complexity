"""Exact structural checks. Hidden labels are used only to audit a correct
guess, never to choose a pivot of the observed off-diagonal matrix."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), F())


def pairs(law, k):
    m = [[F() for _ in range(k)] for _ in range(k)]
    for mask, weight in law:
        assert weight > 0 and len(mask)*3 == k
        for i, j in product(mask, repeat=2):
            m[i][j] += weight
    return m


def complete(b, u, cells):
    k = len(cells)
    return [[u[i][j] + (b[i][j] if i != j else next(
        (b[i][l] for l in range(k) if l != i and cells[i] == cells[l]), F()))
             for j in range(k)] for i in range(k)]


def pivots(m):
    """Choose only on off-diagonal readings. Keep the true diagonal as an audit."""
    ids = list(range(len(m)))
    a = {(i, j): m[i][j] for i, j in product(ids, repeat=2)}
    p = []
    while True:
        e = next(((i, j) for i, j in product(ids, repeat=2) if i != j and a[i, j]), None)
        if e is None:
            break
        i, j = e
        p.extend(e)
        ids = [l for l in ids if l not in e]
        a = {(u, v): a[u, v] - a[u, j]*a[i, v]/a[i, j] for u, v in product(ids, repeat=2)}
    return p, {i: a[i, i] for i in ids if a[i, i]}


def basis(rows):
    chosen, piv = [], {}
    for site, row in rows.items():
        x = list(map(F, row))
        for j, y in piv.items():
            x = [a-x[j]*b for a, b in zip(x, y)]
        j = next((i for i, a in enumerate(x) if a), None)
        if j is not None:
            piv[j] = [a/x[j] for a in x]
            chosen.append(site)
    return chosen


def interpolation(rows, chosen):
    piv = {}
    for t, site in enumerate(chosen):
        x = list(map(F, rows[site]))+[F(i == t) for i in range(len(chosen))]
        for j, y in piv.items():
            x = [a-x[j]*b for a, b in zip(x, y)]
        j = next(i for i, a in enumerate(x) if a)
        piv[j] = [a/x[j] for a in x]

    def at(row):
        n = len(row)
        x = list(map(F, row))+[F()]*len(chosen)
        for j, y in piv.items():
            x = [a-x[j]*b for a, b in zip(x, y)]
        if any(x[:n]):
            return None
        return [-a for a in x[n:]]
    return at


def witness(s):
    """Hidden cell difference in the kernel. Compare integral and half shifts."""
    r = 8
    k = 3*r
    left, right = set(range(r)), set(range(r, 2*r))
    cells = [i//r for i in range(k)]
    law = []
    for j in range(r):
        a = {(i+j) % r for i in range(s)} | {r+(i+j) % r for i in range(r-s)}
        law.extend(((a, F(1, 2*r)), ((left | right)-a, F(1, 2*r))))
    u = pairs(law, k)
    alpha = F(2*s-r, r)
    mass = 2*(r-1)*alpha**2
    b = [[mass*(F(1, 2) if i == j else F(r-2, 4*(r-1))
                if cells[i] == cells[j] else F(1, 4)) if max(i, j) < 2*r else F()
          for j in range(k)] for i in range(k)]
    m = complete(b, u, cells)
    v = [F((i in right)-(i in left), r) for i in range(k)]
    assert all(not dot(row, v) for row in m)
    for a, w in law:
        delta = sum(v[i] for i in a)
        assert abs(delta) == abs(alpha)
        for i, j in product(left, right):
            if s == r:
                assert int(i in a)+delta == int(j in a)
            else:
                assert (int(i in a)+delta).denominator == 2
    return len(law)*r*r


def move(seed):
    # The observed law draws a fixed pad and a uniform pair among 12 labels.
    # A hidden four-set gets every internal pair as residual mass.
    r, k = 7, 21
    rng = Random(seed)
    order = rng.sample(range(k), k)
    pad = set(order[:r-2])
    pool = set(order[r-2:r+10])
    rest = set(range(k))-pad-pool
    y = [(pad | set(e), F(1)) for e in combinations(sorted(pool), 2)]
    obs = pairs(y, k)
    # First determine pivots. Then hide any four remaining pool labels.
    p, _ = pivots(obs)
    available = sorted(pool-set(p))
    assert len(available) >= 8
    hidden = set(available[-4:])
    law = [(a, w) for a, w in y if a-pad <= hidden]
    bg = [(a, w) for a, w in y if not (a-pad <= hidden)]
    cells = [int(i in pool)+2*int(i in hidden)+2*int(i in rest) for i in range(k)]
    m = complete(pairs(bg, k), pairs(law, k), cells)
    chosen, bad = pivots(m)
    assert p == chosen and set(bad) == hidden
    normals = sorted(set(range(k))-set(p)-hidden)
    f = {i: [m[i][j] for j in p] for i in range(k)}

    def row(i, c):
        return f[i]+[int(j == c) for j in range(4)]

    rows = {i: row(i, cells[i]) for i in normals}
    idx = basis({i: f[i] for i in normals})
    idx = basis({i: rows[i] for i in idx+normals})
    at = interpolation(rows, idx)
    dest = sorted(pool.intersection(normals)-set(idx))[:4]
    assert len(dest) == 4
    swaps = list(zip(sorted(hidden), dest))
    changed = []
    for a, w in law:
        bits = [int(i in a) for i in range(k)]
        for i, j in swaps:
            b = dot(at(row(i, cells[j])), [int(l in a) for l in idx])
            assert b in (0, 1)
            bits[i], bits[j] = b, bits[j]+bits[i]-b
        assert set(bits) <= {0, 1} and sum(bits) == r
        changed.append(({i for i, t in enumerate(bits) if t}, w))
    permutation = {i: j for pair in swaps for i, j in (pair, pair[::-1])}
    other = [({permutation.get(i, i) for i in a}, w) for a, w in bg]
    assert pairs(other+changed, k) == obs
    new = complete(pairs(other, k), pairs(changed, k), [cells[permutation.get(i, i)] for i in range(k)])
    assert set(pivots(new)[1]) == set(dest)
    return len(swaps)


def sparse(k):
    # The projections on a pair of Boolean coordinates can be nonbinary
    # precisely on one designated site, while all singletons are binary.
    rows = [list(e) for e in combinations(range(k), 2)]
    cover = set()
    for bits in product((0, 1), repeat=k):
        support = {j for j, (a, b) in enumerate(rows) if bits[a]+bits[b] == 2}
        if len(support) <= 1:
            cover |= support
    assert len(cover) == comb(k, 2)
    return len(cover)


if __name__ == "__main__":
    print("integral and fractional shifts", witness(8), witness(6))
    print("relocated positions", sum(move(s) for s in range(50)))
    print("sparse supports", [sparse(i) for i in (4, 7, 10)])
