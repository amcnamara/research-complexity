"""Exact finite controls for RepairRank. No masks or asymptotic grid backup here."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, lcm
from random import Random
from check_forced import basis
from check_table_span import expand


def rank(rows):
    return len(basis([[int(v * d) for v in row]
                      for row in rows for d in [lcm(*(v.denominator for v in row))]]))


def balanced(u, a):
    return [(i, (i+t) % u) for i in range(u) for t in range(1, a//2+1)]


def packing(points, k):
    """Partition all but O_k(u log u) pairs into cliques on k vertices."""
    m = len(points)//k
    if not m:
        return
    step = factorial(k-1)
    m -= (m-1) % step
    parts = [points[s*m:(s+1)*m] for s in range(k)]
    for x, y in product(range(m), repeat=2):
        yield tuple(g[(x+i*y) % m] for i, g in enumerate(parts))
    for g in parts:
        yield from packing(g, k)


def test_packings():
    pairs = cases = 0
    for k in range(2, 9):
        for u in [*range(2, 35), 67, 129, 257]:
            seen = set()
            for block in packing(list(range(u)), k):
                assert len(block) == k and set(block) <= set(range(u))
                for edge in combinations(sorted(block), 2):
                    assert edge not in seen
                    seen.add(edge)
            gap = u*(u-1)//2 - len(seen)
            assert 0 <= gap <= factorial(k)*u*u.bit_length()
            cases += 1
            pairs += len(seen)
    print('clique packings, distinct pairs', cases, pairs)


def check_inequality(n, directions, loss, touches):
    assert 0 <= loss <= directions
    for r in range(1, n+2):
        assert r*(r+1)*loss <= r*(r-1)*directions + n
    assert 2*loss <= touches


def decoder(u, p, *, cliques=None, varying=None):
    """h=0 supplies anchor labels. All other layers have a center i per word."""
    layers = 3 if varying else 2
    q = layers*u
    assert q < p <= 2*q and all(p % k for k in range(2, p))
    a = [tuple(pow(t, h, p) for h in range(u)) for t in range(q)]
    rows, peak, directions, touches = [], 0, 0, set()
    for z in range(q):
        i = z % u
        if z < u:
            for j in range(u):
                rows.append([int(j*q+z == k) for k in range(u*q)])
            continue
        c = [[0]*(q*u) for _ in range(u)]
        anchors = list(range(u))
        if varying:
            rng, excess = varying
            anchors = rng.sample([y for y in range(q) if y != z], u)
        chosen = [a[h] for h in anchors]
        for h, w in zip(anchors, expand(a[z], chosen)):
            c[i][i*q+h] = w
        offsets = {j: {} for j in range(u) if j != i}
        if varying:
            fresh = rng.sample([y for y in range(q) if y not in anchors], excess)
            for j in offsets:
                offsets[j] = {y: rng.choice((-2, -1, 1, 2)) for y in fresh}
        else:
            for block in cliques:
                if i in block:
                    for j in block:
                        if j != i:
                            assert not offsets[j]
                            offsets[j] = {u+k: 1 for k in block if k != i}
        for j, weights in offsets.items():
            c[j][j*q+z] = 1
            for y, coeff in weights.items():
                c[j][i*q+y] += coeff
                for h, w in zip(anchors, expand(a[y], chosen)):
                    c[j][i*q+h] -= coeff*w
        directions += rank([c[j][i*q:(i+1)*q] for j in offsets])
        used = {t for row in c for t, b in enumerate(row) if b}
        peak = max(peak, len(used))
        touches.update(t for t in used if t//q == i and t % q >= u and t % u != i)
        assert len(used) <= 3*u-2
        if varying:
            assert len(used) <= 2*u-1+excess
        for j, row in enumerate(c):
            for g, h in product(range(u), repeat=2):
                v = sum(row[g*q+y]*a[y][h] for y in range(q) if row[g*q+y])
                assert v == (a[z][h] if g == j else 0)
        rows += c
    n = (u-1)*(q-u)
    total = rank(rows)
    pivots = [j*q+z for z in range(u, q) for j in range(u) if z % u != j]
    minor = [[rows[z*u+j][t] for t in pivots]
             for z in range(u, q) for j in range(u) if z % u != j]
    loss = n-rank(minor)
    assert total >= u*u+n-loss
    check_inequality(n, directions, loss, len(touches))
    if not varying:
        assert total == u*u+n-loss
        assert loss == sum(len(block)-1 for block in cliques)
        assert directions == sum(map(len, cliques))
    return peak, directions, loss, (q-u)*u**3


def tests():
    count = entries = 0
    for u, p in ((3, 7), (4, 11), (5, 11), (6, 13), (7, 17)):
        for a in range(u):
            peak, directions, loss, tested = decoder(u, p, cliques=balanced(u, a))
            assert peak <= 2*u-1+a
            assert 2*loss == directions == 2*u*(a//2)
            count += 1
            entries += tested
    print('anchored caps, unit coefficients', count, entries)
    triples = [tuple((i+j) % 7 for j in (0, 1, 3)) for i in range(7)]
    for u, p, blocks in ((3, 7, [(0, 1, 2)]), (4, 11, [tuple(range(4))]),
                         (7, 17, triples)):
        peak, directions, loss, tested = decoder(u, p, cliques=blocks)
        k = len(blocks[0])-1
        assert k*directions == u*(u-1) == (k+1)*loss
        assert peak == 3*u-2 > 2*u-1+(u-1)//k
        print('clique u, peak, directions, loss, unit coefficients',
              u, peak, directions, loss, tested)
    rng = Random(177)
    count = entries = 0
    for u, p in ((3, 11), (4, 13), (5, 17)):
        for a in range(u):
            for _ in range(3):
                peak, directions, loss, tested = decoder(u, p, varying=(rng, a))
                entries += tested
                count += 1
    print('variable bases, unit coefficients', count, entries)


if __name__ == '__main__':
    tests()
    test_packings()
