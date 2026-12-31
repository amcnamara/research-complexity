"""Exact arithmetic at published-in-this-ticket four-dimensional fixtures.

Only the fixed simplex tie data in guards.py are used. There is no circuit
generator, pricing oracle, optimization routine, or graph search.
"""
from itertools import permutations

from guards import SIMPLEX, STRESS, add, dot, fixture, frozen, rank, trials

B = 2**20
V = (1, B, B**2, B**3)
H = 2**86
K = 2**256
L = 2**640
M = 2**900+1
T = 2**24
DEPTH = 2**2000


def scale(c, x):
    return tuple(c*a for a in x)


def cap(w, y):
    assert w > 0
    assert abs(y) != w
    return max(-w, min(y, w))


def read(gates, u, k, central):
    assert gates in (SIMPLEX, STRESS) and k in (2, 3)
    gs, dirs = fixture(gates, u)
    ts = trials(gates, u, gs)
    r = max(c for l, c, *_ in ts if l <= k)
    low = max([0]+[c for l, c, *_ in ts if l < k])
    assert (low == 0) == central
    shifts = [add(scale(j, u), scale(2*r, V)) for j in (K, K+1)]
    (a, ad), (b, bd) = (fixture(gates, p) for p in shifts)
    assert rank(ad+bd) == 0  # every wire at both shifted arguments is a point
    size = len(gs)
    active = [r-min(r, max(0, 2*abs(x)-(4*H+1)*r)) for x in a]
    left = [min(r, max(0, 2*x-r)) for x in a]
    # On these exact fixtures all comparison bits are far from transition
    # or constant zero. No Boolean guarantee is assumed off tight centers.
    assert all(v in (0, r) for v in active+left)
    rows = frozen(gates, left, [True]*size)
    chosen = next((i for i in range(size) if active[i] and any(j % 2 for j in rows[i])), None)
    bits = [r if i == chosen else 0 for i in range(size)]
    if central:
        assert chosen is not None and rank(dirs) == k
        assert all((v == 0) == bool(x) for v, x in zip(gs, active))
        for i in range(size):
            if active[i]:
                assert a[i] == b[i] == 2*r*dot(rows[i], V)
            else:
                assert a[i]*b[i] > 0
                assert min(abs(a[i]), abs(b[i])) > (2*H+2)*r
    y, z = [], []
    for i in range(size):
        w = (1+2*H)*r + L*low
        h = r+2*H*bits[i]+L*low
        y.append(cap(w, b[i])-cap(w, a[i]))
        z.append(cap(h, b[i])-cap(h, a[i]))
    code = sum(2*T**(i+1)*y[i]+z[i] for i in range(size))
    margin = M*code + low
    if central:
        assert not any(y+z) and margin == 0
    return margin, y, z, rows, list(map(bool, active)), chosen


def transverse(gates, u, k, top):
    gap, _, _, rows, keep, j = read(gates, u, k, True)
    assert gap == 0
    a = tuple(sum(2*T**(i+1)*row[c] for i, row in enumerate(rows) if keep[i])
              + rows[j][c] for c in range(4))
    # Affine support in the five simplex labels. No proper subface contains it.
    assert {i for i, x in enumerate((-sum(a), *a)) if x} == set(top)
    assert any(v % 2 for v in a)
    for h in [scale(sign, tuple(int(j == c) for j in range(4)))
              for c in range(4) for sign in (-1, 1)]:
        w = add(scale(DEPTH, u), h)
        assert rank(fixture(gates, w)[1]) < k or dot(a, h) == 0
        val, ys, zs, local, act, choice = read(gates, w, k, rank(fixture(gates, w)[1]) == k)
        assert (rows, keep, j) == (local, act, choice)
        assert ys == [dot(t, h) if keep[i] else 0 for i, t in enumerate(rows)]
        assert zs == [dot(t, h) if i == j else 0 for i, t in enumerate(rows)]
        assert abs(val-M*dot(a, h)) < M
        if dot(a, h):
            assert val*dot(a, h) > 0
    return a


def flags(gates):
    # The tied block is highest. Lower labels are in strict order.
    counts = {1: 0, 2: 0, 3: 0}
    lines = set()
    full = set()
    tested = set()
    for order in permutations(range(5)):
        if order[0] > order[1]:
            continue
        full.add(order)
        for k in (3, 2, 1):
            winners = order[:k+1]
            scores = {x: (0 if i <= k else k-i) for i, x in enumerate(order)}
            u = tuple(scores[i]-scores[0] for i in range(1, 5))
            if u in tested:
                continue
            tested.add(u)
            counts[k] += 1
            assert rank(fixture(gates, u)[1]) == k
            for block in range(k+1, 4):
                assert read(gates, u, block, False)[0] != 0
            if k > 1:
                a = transverse(gates, u, k, winners)
                if k == 2:
                    lines.add(tuple(sorted(winners)))
    assert counts == {3: 5, 2: 20, 1: 60}
    assert len(lines) == 10
    print(f"{len(gates)} gates, {len(full)} flags, {counts} ordered centers, {len(lines)} triple supports")


if __name__ == "__main__":
    flags(SIMPLEX)
    flags(STRESS)
