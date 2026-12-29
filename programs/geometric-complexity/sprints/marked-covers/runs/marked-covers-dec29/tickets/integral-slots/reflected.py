"""The reflected printer at the fixed supplied action. Exact integer arithmetic."""
import argparse
from collections import Counter
from io import StringIO
import json
from math import factorial

from filling import emit, orientations, rows
from transport import ONE, propagate, times
from walk import ID, S, SOURCE, SUPPLIED, inv, lift, mul, perm, power, slots, tree

TOP = tuple(tuple(map(int, v)) for v in SUPPLIED)
KEEP = (*range(11), 13, 14, 20, 22, 24)
PI = ((1, 0, 3, 2, 4), ID, (0, 3, 2, 4, 1), (3, 2, 4, 1, 0))
COUNTS = {1: 276, 2: 8, 3: 40, 5: 190}
LIMIT = 2*COUNTS[1] + COUNTS[2] + COUNTS[3] + 3


def blocks(t):
    return [(abs(i), n if i > 0 else -n) for row in rows(4, SOURCE, 30*t)
            for i, n in row]


def profile():
    """Trace the zero parameter word, recording slot types and cap starts."""
    def append(p, q):
        return tuple(q[j] for j in p)

    def inverse(p):
        return tuple(p.index(j) for j in ID)

    def order(p):
        q = ID
        for n in range(1, 6):
            q = append(q, p)
            if q == ID:
                return n
        raise AssertionError(p)

    names = list(range(8))
    arcs = [tuple(i-1 for i in c) for c in TOP for _ in range(2)]
    path = [ID]*8
    counts = Counter()
    for (index, e), (j, f) in zip(blocks(0), blocks(1), strict=True):
        i = index-1
        assert index == j and (f-e) in (120, -60, -120, -180)
        a, b = arcs[i:i+2]
        assert order(a) == order(b) == 2
        counts[order(append(a, b))] += 1
        if e:
            assert abs(e) == 1
            u, v = (i, i+1) if e > 0 else (i+1, i)
            over = arcs[v]
            path[names[u]] = append(path[names[u]], over)
            arcs[u] = append(append(over, arcs[u]), over)
            arcs[u], arcs[v] = arcs[v], arcs[u]
            names[u], names[v] = names[v], names[u]
    assert counts == COUNTS and len(blocks(0)) == 514
    assert names == [1, 2, 6, 0, 3, 5, 4, 7]
    start = [None]*4
    s, prefix = 0, ID
    for _ in range(4):
        j = names.index(s)
        back = names[j ^ 1]
        prefix = append(prefix, path[s])
        start[j//2] = append(prefix, arcs[j]) if j % 2 else prefix
        prefix = append(prefix, inverse(path[back]))
        s = back ^ 1
    assert tuple(start) == PI and prefix == ID and s == 0
    print("slot counts", dict(counts), "cap starts", start, "degree bound", LIMIT)


def identities(a):
    """Four cap blocks and one slope block. Check the ten identities."""
    for i, j in enumerate(PI[0]):
        assert all(sum(col) == 0 for col in zip(*(a[5*b+i] for b in range(4))))
        d = tuple(map(sum, zip(*(a[5*b+p[i]] for b, p in enumerate(PI)))))
        assert d == tuple(x-y for x, y in zip(a[20+j], a[20+i]))


def det(square):
    """Signed determinant by exact fraction-free elimination."""
    a = [list(r) for r in square]
    assert all(len(r) == len(a) for r in a)
    prev = sign = 1
    for j in range(len(a)-1):
        i = next((i for i in range(j, len(a)) if a[i][j]), None)
        if i is None:
            return 0
        if i != j:
            a[j], a[i] = a[i], a[j]
            sign *= -1
        for i in range(j+1, len(a)):
            for h in range(j+1, len(a)):
                n = a[j][j]*a[i][h] - a[j][h]*a[i][j]
                val, rem = divmod(n, prev)
                assert rem == 0
                a[i][h] = val
        prev = a[j][j]
    return sign * a[-1][-1]


def matrix(t):
    boxes = blocks(t)
    a, w, travel = lift(SUPPLIED, boxes)
    assert w == 9 + 13380*t and travel == [0, 6, 7, 4, 5, 3, 2, 1]
    if t > 0:
        assert sum(abs(e) for i, e in boxes) == 58020*t + 13
    assert len(a) == 25
    identities(a)
    return a


def value(t):
    a = matrix(t)
    return det([a[i] for i in KEEP])


def printed(parameter):
    stream = StringIO()
    emit({"strands": 8, "crossings": list(SOURCE), "start_down": 1}, parameter, stream)
    job = json.loads(stream.getvalue())
    assert job["strands"] == 8 and job["slope"] == [1, 15] and job["start_down"] == 1
    word = job["crossings"]
    assert len(word) == 1934*parameter + 13
    return word


def literal(word):
    """Individual positive and negative crossings, no full-twist formula."""
    order = list(range(8))
    one = tuple((i, (0,)*16) for i in S)
    keep = [j for j in range(20) if j not in tree(SUPPLIED)]
    gen = [tuple((x-1, tuple(int(j == 5*k+i) for j in keep))
                 for i, x in enumerate(p)) for k, p in enumerate(TOP)]
    arc = [x for g in gen for x in (g, inv(g))]
    raw, w = [one]*8, 0
    signs, _ = orientations(8, word, 1)
    for e in word:
        j = abs(e)-1
        u, v = (j, j+1) if e > 0 else (j+1, j)
        over = arc[v] if e > 0 else inv(arc[v])
        p, q = order[u], order[v]
        raw[p] = mul(raw[p], over)
        w += signs[p]*signs[q]*(1 if e > 0 else -1)
        arc[u] = mul(inv(over), mul(arc[u], over))
        arc[u], arc[v] = arc[v], arc[u]
        order[u], order[v] = q, p
    m = gen[0]
    longitude, s = power(m, -w), 0
    for _ in range(4):
        back = order[order.index(s) ^ 1]
        longitude = mul(mul(longitude, raw[s]), inv(raw[back]))
        s = back ^ 1
    rels = [mul(x, y) for x, y in zip(arc[::2], arc[1::2])]
    rels.append(mul(m, power(longitude, 15)))
    assert s == 0 and perm(longitude) == perm(m) and all(perm(v) == ID for v in rels)
    return [r for v in rels for _, r in v], w


def short():
    assert tree(SUPPLIED) == [0, 2, 10, 12]
    assert matrix(0) == lift(SUPPLIED, slots(SOURCE))[0]
    for parameter in range(2, 30, 2):
        out = propagate(TOP, printed(parameter))
        bad = [j+1 for j, (x, y) in enumerate(zip(out[::2], out[1::2]))
               if times(x, y) != ONE]
        assert bad and bad[0] == (2 if parameter in (16, 28) else 1)
    print("first failed cap is 2 at 16 and 28, 1 for other even residues below 30")
    f = [value(t) for t in range(12)]
    assert f[0] == -37632
    assert [v % 11 for v in f[:11]] == [10, 7, 4, 6, 3, 4, 5, 2, 4, 9, 7]
    assert (f[0] % 121, f[11] % 121) == (120, 109)
    print("signed mod 121", [v % 121 for v in f])
    for t in range(3):
        s = str(-f[t])
        print("parameter", 30*t, "digits", len(s), "leading", s[:20], "trailing", s[-20:])


def degree():
    """Exact forward differences, using the proved bound of 603."""
    a = [value(t) for t in range(LIMIT+1)]
    first = []
    while a:
        first.append(a[0])
        a = [y-x for x, y in zip(a, a[1:])]
    assert all(v < 0 for v in first[:265]) and not any(first[265:])
    assert first[264] % factorial(264) == 0
    lead = -first[264] // factorial(264)
    print("signed forward differences at 0 strictly negative for 0..264, then zero")
    print("absolute leading coefficient", len(str(lead)), "digits, beginning", str(lead)[:20])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--literal", action="store_true", help="also lift every crossing at 30 and 60")
    parser.add_argument("--degree", action="store_true", help="also check every forward difference")
    args = parser.parse_args()
    profile()
    short()
    if args.literal:
        for t in (1, 2):
            word = printed(30*t)
            assert literal(word) == (matrix(t), 9+13380*t)
            print("literal matrix matches at", len(word), "crossings")
    if args.degree:
        degree()
