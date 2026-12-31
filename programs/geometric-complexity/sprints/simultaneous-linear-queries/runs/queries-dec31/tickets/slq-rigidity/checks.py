"""Exact small controls for the slot identity and the flow-list construction."""

from collections import Counter
from itertools import product
from math import prod


def quadrants(a):
    b = len(a) // 2
    return [
        [row[j : j + b] for row in a[i : i + b]]
        for i in (0, b)
        for j in (0, b)
    ]


def plus(a, b, sign=1):
    return [[x + sign * y for x, y in zip(r, s)] for r, s in zip(a, b)]


def forms(a, right):
    """Input-side linear forms, ordered by the seven products."""
    if len(a) == 1:
        yield a[0][0]
        return
    x, y, z, w = quadrants(a)
    if right:
        factors = [plus(x, w), x, plus(y, w, -1), plus(z, x, -1),
                   w, plus(x, y), plus(z, w)]
    else:
        factors = [plus(x, w), plus(z, w), x, w,
                   plus(x, y), plus(z, x, -1), plus(y, w, -1)]
    for factor in factors:
        yield from forms(factor, right)


def reassemble(stream, b):
    if b == 1:
        return [[next(stream)]]
    a, c, d, e, f, g, h = [reassemble(stream, b // 2) for _ in range(7)]
    upper = plus(plus(plus(a, e), f, -1), h), plus(d, f)
    lower = plus(c, e), plus(plus(plus(a, c, -1), d), g)
    return [x + y for pair in (upper, lower) for x, y in zip(*pair)]


def slot_control():
    # Force two inner blocks per group and both kinds of padding.
    # Small toy parameters test (3)-(4), not the asymptotic storage bound.
    u, b, g = 5, 2, 2
    q = 25
    m, p = (u + b - 1) // b, (u + b*g - 1) // (b*g)
    slots = m * p * 7
    # On each matrix unit compute all left forms in advance.
    left = {}
    for r, s, i, j, k in product(range(u), range(u), range(m), range(p), range(g)):
        block = [[int((r, s) == ((j*g+k)*b+y, i*b+x))
                  for y in range(b)] for x in range(b)]
        left[r, s, i, j, k] = list(forms(block, False))
    for a in ([0]*u, [u**4-1]*u, [0, 624, 52, 11, 347]):
        X = [[(a[r] // q**t) % q if r < u else 0 for t in range(b)]
             for r in range(p*g*b)]
        # One list, chosen independently of the output and the input matrix.
        addresses = {}
        for j in range(p):
            right = [list(forms(X[k*b:(k+1)*b], True)) for k in range(j*g, (j+1)*g)]
            for h, weights in enumerate(zip(*right)):
                assert max(map(abs, weights)) <= b * (q-1)
                addresses[j, h] = weights
        assert m * len(addresses) == slots
        for r, s in product(range(u), repeat=2):
            out = []
            for i in range(m):
                row = [0]*b
                for j in range(p):
                    readings = [sum(w * left[r, s, i, j, k][h]
                                    for k, w in enumerate(addresses[j, h]))
                                for h in range(7)]
                    result = reassemble(iter(readings), b)
                    for t in range(b):
                        row[t] += sum(q**l * x for l, x in enumerate(result[t]))
                out.extend(row)
            assert out[:u] == [a[r] * (s == t) for t in range(u)]
    # Larger recursive identities on signed inputs.
    for d in range(1, 5):
        b = 2**d
        a = [[(i+2)*(3-j) for j in range(b)] for i in range(b)]
        x = [[(5*i + 13*j + i*j) % 23 for j in range(b)] for i in range(b)]
        ys = list(forms(x, True))
        assert len(ys) == 7**d and max(map(abs, ys)) <= b*22
        vals = [f*t for f, t in zip(forms(a, False), ys)]
        assert reassemble(iter(vals), b) == [
            [sum(v*w for v, w in zip(r, c)) for c in zip(*x)] for r in a
        ]
    print("75 common-list matrix-unit tests and four product depths passed")


def flow_control(q):
    # Cycle on eight vertices, plus the four antipodal edges.
    n = 8
    classes = ([0, 2], [1, 3], [4, 6], [5, 7])
    counts = [Counter() for _ in classes]
    lists = []
    for start, *matching in product(range(q), repeat=5):
        prev = start
        labels = []
        for v in range(n):
            delta = (-1 if v < 4 else 1) * matching[v % 4]
            cur = (prev + delta) % q
            labels.append((v, prev, cur))
            prev = cur
        assert prev == start
        for v in range(4):
            assert (labels[v][1]-labels[v][2]) % q == matching[v]
            assert (labels[v+4][2]-labels[v+4][1]) % q == matching[v]
        for j, cls in enumerate(classes):
            counts[j][tuple(labels[v] for v in cls)] += 1
        lists.append(labels)
    for freq in counts:
        assert len(freq) == q**4 and set(freq.values()) == {q}
    # Inequality (23) raised to the fourth power with integer cross-products.
    for t in range(1, q*q+1):
        caps = [min(q*q, t+i % 3) for i in range(n)]
        hits = sum(all(x*q+y < caps[i] for i, x, y in labels) for labels in lists)
        assert hits**4 * (q*q)**n <= len(lists)**4 * prod(caps)
        assert hits**4 * (n*q*q)**n <= len(lists)**4 * sum(caps)**n
    print(f"q={q}: {len(lists)} flows, all four independence tests and {q*q} sets passed")


if __name__ == "__main__":
    slot_control()
    for radix in (2, 3, 4):
        flow_control(radix)
