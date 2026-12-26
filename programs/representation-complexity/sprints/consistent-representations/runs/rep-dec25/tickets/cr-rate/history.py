"""Check the contraction, limiting slopes and adverse histories in history.md.

The search for eight supporting numbers uses ordinary floats. The actual
test of each proposed tangent uses single.Box, including the coverage.
"""
from itertools import combinations, product
from math import isqrt
import sys

from single import A, C, D, Box, S, center, certificate, dot
from lower import MATCH, slope

N = range(8)
TRIPLES = sorted(product([1, -1], repeat=3), key=lambda x: -x[0]*x[1]*x[2])
MASKS = sorted(set(tuple(a*b for a, b in zip(x, y))
                   for x in TRIPLES for y in TRIPLES))


def output(i, j):
    if i != j and i//4 == j//4:
        return (min(i, j), max(i, j))
    return tuple(a*b for a, b in zip(TRIPLES[i], TRIPLES[j]))


def channel(q):
    keys = sorted({output(i, j) for i in N for j in N})
    assert len(keys) == 17
    K = [[Box(0)]*17 for _ in N]
    for i in N:
        for j in N:
            key = keys.index(output(i, j))
            assert K[i][key].b == 0
            K[i][key] = q[j]
    p = [dot(q, col) for col in zip(*K)]
    assert all(x.a > 0 for x in p)
    V = [[x/y for x, y in zip(row, p)] for row in K]
    return K, p, V


def small(q, K, V, start, eta):
    R = [[q[j]*dot(K[i], V[j]) for j in N] for i in N]
    tv = max(sum((u-v).mag() for u, v in zip(row, other))
             for row, other in combinations(R, 2))
    assert 2*(((eta*start.ln()).exp()-1)/(start-1)).a > tv
    return tv/(2*S)


def guess(Ki, V, i, fraction):
    # Positive coordinates on the support of output given i.
    def val(x):
        return (x.a+x.b)/(2*S)

    w = list(map(val, Ki))
    cols = [list(map(val, col)) for col in zip(*V)]
    y = [float(j != i)/7 for j in N]
    for _ in range(400):
        t = [col[i]*fraction+(1-fraction)*dot(col, y) for col in cols]
        g = [dot(row, [u/v for u, v in zip(w, t)]) for row in zip(*cols)]
        if max(g[j] for j in N if j != i)-dot(y, g) < 1e-5:
            break
        y = [a*b for a, b in zip(y, g)]
        y = [p/sum(y) for p in y]
    return list(map(lambda z: Box(str(z)), t))


def large(q, K, V, i, eta, left, right, depth=0):
    assert depth < 20
    mid = (left+right)//2
    cols = [z for z in range(17) if K[i][z].a > 0]
    assert len(cols) == 8
    w = [K[i][z] for z in cols]
    W = [[row[z] for z in cols] for row in V]
    t = guess(w, W, i, min(.99999999, mid*(q[i].a+q[i].b)/(2*S*S)))
    assert min(x.a for x in t) > 0
    offset = dot(w, [x.ln() for x in t])-1
    h = [x/y for x, y in zip(w, t)]
    ell = [dot(row, h) for row in W]
    other = max(ell[j].b for j in N if j != i)
    z = Box(other, other)
    # The affine bound is extended to the rounded upper endpoint.
    def test(endpoint):
        m = Box(endpoint, endpoint)
        return (offset+z+(ell[i]-z)*q[i]*m-eta*m.ln()).b < 0

    if test(left) and test(right):
        return 1
    return (large(q, K, V, i, eta, left, mid, depth+1)
            + large(q, K, V, i, eta, mid, right, depth+1))


def entropy(q):
    return -sum(x*x.ln() for x in q)


def check(name, indices, mult, start, eta, price):
    q = [center[i]+Box(-10**20, 10**20) for i in indices]
    b = center[mult]+Box(-10**20, 10**20)
    start, eta, price = map(Box, [start, eta, price])
    K, p, V = channel(q)
    tv = small(q, K, V, start, eta)
    count = sum(large(q, K, V, i, eta, start.a, (1/q[i]).b) for i in N)

    assert [TRIPLES[i][0]*TRIPLES[i][1]*TRIPLES[i][2] for i in N] == [1]*4+[-1]*4
    seen = set()
    ratios = []
    for row in MATCH:
        pairs = list(zip(row[::2], row[1::2]))
        masks = {tuple(x*y for x, y in zip(TRIPLES[i], TRIPLES[j])) for i, j in pairs}
        assert len(masks) == 1
        seen.update(masks)
        a0, a1, a2, a3 = [q[i]*q[j] for i, j in pairs]
        total = a0+a1+a2+a3
        c = 4*slope((a0+a2)/total)*slope((a0+a3)/total)
        coeff = isqrt(c.a*S)
        ratios.append(Box(coeff, coeff)*a0*a1/total)
    assert seen == {mask for mask in MASKS if sum(mask) == -1}
    value = sum(ratios)/b
    assert eta.b < price.a and price.b < value.a
    # Deterministic past. Joint loss versus a one-history bound.
    adverse = entropy(p)/(2*entropy(q))
    assert adverse.a > price.b and adverse.a > eta.b
    print(name, "R max row TV <=", round(tv+1e-7, 7), "tangents", count)
    print("  limiting price lower bound >", (value.a*10**6//S)/10**6,
          "joint loss >", (adverse.a*10**6//S)/10**6)


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Assertions required")
    certificate()
    check("a", A, 11, "1.7", ".503", ".505")
    check("c", C, 12, "2.4", ".597", ".598")
    check("c twin", D, 12, "2.4", ".597", ".598")
