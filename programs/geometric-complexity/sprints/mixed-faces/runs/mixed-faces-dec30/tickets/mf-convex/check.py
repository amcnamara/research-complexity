"""Exact finite author tests for convex contact. Run with python3 -B."""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha1
from itertools import combinations, product
from pathlib import Path
from types import SimpleNamespace


def banks(p, m):
    return tuple(range(p)), tuple(range(p, p+m)), tuple(range(p+m, p+2*m))


def prices(groups, profile, k=1):
    s, x, y = groups
    w = {(a,): 0 for a in s+x+y}
    w.update({e: -2*k for e in combinations(s, 2)})
    w.update(dict.fromkeys(product(x, y), 0))
    for j, (fixed, q) in zip(s, profile):
        w[j,] = k*(1-sum(q))
        w.update(dict.fromkeys(product([j], x+y), 0))
        w.update({(j, i): k*(2*v-1) for i, v in zip(fixed, q)})
    return w


def combine(a, b, t):
    return {e: u+t*(b[e]-u) for e, u in a.items()}


def bits(n):
    return tuple(product((0, 1), repeat=n))


@lru_cache(None)
def atoms(groups):
    s, x, y = groups
    keys = prices(groups, [(x, (0,)*len(x))]*len(s))
    return [(z, [e for e in keys if all(z[i] for i in e)]) for z in bits(len(s+x+y))]


def support(groups, w):
    scores = [(sum(w[e] for e in edges), z) for z, edges in atoms(groups)]
    h = max(v for v, z in scores)
    return h, {z for v, z in scores if v == h}


def parent():
    # Use the same bytes as the mf-bridge handback. No import side effects.
    f = Path(__file__).resolve().parent.parent / "mf-bridge" / "replay.py"
    data = f.read_bytes()
    assert sha1(b"blob %d\0" % len(data)+data).hexdigest() == "caf7e3f4efba3d2de5692aa8b4fb3d4afce72a18"
    env = dict(__name__="parent", tape=[], gates=[])
    exec(compile(data, str(f), "exec"), env)
    return SimpleNamespace(**env)


def midpoint():
    g = banks(2, 1)
    s, x, y = g
    _, win = support(g, prices(g, [(x, (0,)), (y, (1,))]))
    assert len(win) == 4 and all(z[2]*z[3] == z[1]*z[2] for z in win)
    assert (1, 0, 0, 1) in win
    g = banks(2, 2)
    s, x, y = g
    old = parent()
    eps = Q(1, 128)
    ends = []
    for c in (0, 1):
        w = prices(g, [(x, (1, 0)), (x, (c, c))])
        w[x[0], y[0]] = eps
        assert support(g, w)[0] == old.execute(w, g)[0] == 1 + eps
        ends.append(w)
    mid = combine(*ends, Q(1, 2))
    lower, _, margin, height, *_ = old.execute(mid, g)
    intended = support(g, mid)[0]
    assert margin < 0 and height == 0
    assert intended == 1+eps and lower == 1-2*eps
    a = [[1, 0], [Q(1, 2), Q(1, 2)]]
    wire = lambda z: [[old.Wire(v) for v in row] for row in z]
    out = old.mat2(wire(a), wire([[eps, 0], [0, 0]]), old.Wire(1))
    assert [v.v for v in out[0]] == [3*eps, 0]
    print("midpoint required, guarded, unit-height first mode", intended, lower, 1+3*eps)


def contact():
    g = banks(2, 2)
    s, x, y = g
    count = 0
    for j, q, r, zbits, free in product(s, bits(2), bits(2), bits(4), bits(2)):
        # Split the other fixed word into two opposite responses.
        ends = []
        for f in (r, tuple(1-u for u in r)):
            w = prices(g, [(x, q if i == j else f) for i in s], 2048)
            w[j,] += 128
            for e, u in zip(product(x, y), zbits):
                w[e] = 2*u-1
            for b, u in zip(y, free):
                w[j, b] = 6*(2*u-1)
            ends.append(w)
        pred = 2048+128+sum(max(0, w[j, b]+sum(u*w[a, b] for a, u in zip(x, q))) for b in y)
        word = tuple(int(i == j) for i in s)+q+free
        for w in [*ends, combine(*ends, Q(1, 2)), combine(*ends, Q(1, 3))]:
            assert support(g, w) == (pred, {word})
            count += 1
    print("contact and complete optimizer sets", count)


if __name__ == "__main__":
    midpoint()
    contact()
