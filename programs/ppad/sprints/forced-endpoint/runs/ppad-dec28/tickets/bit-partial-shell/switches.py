"""Realize every minimal collision on small six-local binary proposals."""
from functools import cache
from itertools import product
from views import LINE, SITES, code, masks, ports, ring, tile, windows, witness
from tiles import hits


def recipe(how, yes, no):
    reverse = False
    moved = None
    fill = 0
    if how == 'move':
        ((u, v),), ((p, q),) = yes-no, no-yes
        if u == p:
            moved, side = (u, v), q
        else:
            assert v == q
            moved, side, reverse = (v, u), p, True
        assert set(moved) <= set(LINE) and side in (-2, 2)
        fill = int(side < 0)
        if reverse:
            yes = frozenset((b, a) for a, b in yes)
        no = yes - {moved}
    # Convert the remote symbols to distinct spare tags.
    spare = {-2: iter((1, 2)), 2: iter((6, 7))}

    def tag(a):
        return 4+a if a in LINE else next(spare[a])

    succ, pred, gates = {}, {}, {}
    for a, b in sorted(yes | no):
        u, v = tag(a), tag(b)
        assert u != v and u not in succ and v not in pred
        succ[u], pred[v] = v, u
        if (a, b) in yes ^ no:
            gates[u] = int((a, b) in no)
    return succ, pred, gates, None if moved is None else 4+moved[1], fill, reverse


def proposals(params):
    # One graph edge per group. Bits are c, b, U (two), V (two), z (two), tag (three).
    succ, pred, gates, moved, fill, reverse = params
    start = 3*fill
    s, p = [], []
    for i in range(2048):
        c, b = i >> 10, (i >> 9) & 1
        u, v = (i >> 7) & 3, (i >> 5) & 3
        z, r = (i >> 3) & 3, i & 7
        a, h = r, r
        x, y = 0, 0
        if not b:
            if not c:
                a, h = r | 1, r & 6
        else:
            if not c:
                a, h = succ.get(r, r), pred.get(r, r)
            x = start ^ (2*int(gates.get(r) == 0 and u == 3) +
                         int(gates.get(r) == 1 and v == 3))
            y = start if r == moved else z
            if reverse:
                a, h, x, y = h, a, y, x
        s.append((i & ~31) | (x << 3) | a)
        p.append((i & ~31) | (y << 3) | h)
    return s, p


def cap(f):
    masks = [0]*11
    for i, a in enumerate(f):
        for j in range(11):
            masks[j] |= a ^ f[i ^ (1 << j)]
    return max(sum((w >> i) & 1 for w in masks) for i in range(11))


@cache
def graph(how, yes, no):
    data = recipe(how, yes, no)
    s, p = proposals(data)
    assert p[0] == 0 and s[0] == 1 and p[1] == 0
    assert max(cap(s), cap(p)) <= 6
    out = {i: j for i, j in enumerate(s) if i != j and p[j] == i}
    pre = {j: i for i, j in out.items()}
    assert len(out) == len(pre)
    assert all(max(i, j) < 1024 for i, j in out.items())
    return out, pre, data[4]


def view(out, pre, root):
    def offset(a):
        return None if a is None else min(2, max(-2, a-root))
    return tuple(tuple(offset(pointer.get(root+i)) for i in LINE) for pointer in [out, pre])


def check(t, k, mask):
    how, yes, no = witness(t, k, mask)
    out, pre, fill = graph(how, yes, no)
    data = [set(), set()]
    tests = 0
    for u, v in product(range(4), repeat=2):
        root = 512 + (u << 7) + (v << 5) + 24*fill + 4
        w = view(out, pre, root)
        assert w in ALL
        if (u == 3) == (v == 3):
            continue
        expected = int(v == 3)
        actual = ports(w, 0)
        sign = 1 if k in (0, 2) else -1
        got = {p[:3]: p[3] for p in hits(tile(actual[0, 0], False))}
        assert got.get(SITES[k], 0) == expected * sign
        data[expected].add(code(actual, k, t))
        a, b, _ = SITES[k]
        for i, j in ring(t):
            x, y = 48*1024+16*root+a+i, 16*root+1+b+j
            assert ((x >> 9) & 15) == ((y >> 9) & 15) == 4*u+v
            tests += 1
    (xs,), (ys,) = data
    assert xs ^ ys == mask
    return tests


def crosses(n):
    # Red endpoint x, blue endpoint not y. Independent iff x is a subset of y.
    def good(x, y):
        return not (x & ~y)
    words = list(product(range(1 << n), repeat=2))
    for (x, u), (y, v) in product(words, repeat=2):
        a, b = good(x, y), good(u, v)
        c, d = good(y, x), good(v, u)
        assert (a and c) == (x == y) and (b and d) == (u == v)
        for decision in (False, True):
            if (a != b and a != decision) or (c != d and c != decision):
                continue
            assert (u != v if decision else x != y) or (x, u) == (y, v)
    return len(words)**2


ALL = set(windows())
if __name__ == '__main__':
    runs = [check(t, k, mask) for t in range(2, 10) for k in range(4)
            for mask in masks(t, k)]
    print('graphs', graph.cache_info().currsize, 'differences', len(runs),
          'exclusive words', 6*len(runs), 'coordinate tests', sum(runs))
    print('crossed pairs of double-pass inputs', crosses(4))
