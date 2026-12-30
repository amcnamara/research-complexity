"""Exact finite controls for signed-permutation readings and clipping."""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial
from random import Random


def directions(m):
    for p in permutations(range(m)):
        for s in product((-1, 1), repeat=m):
            yield tuple(s[a] * int(p[a] == b) for a, b in product(range(m), repeat=2))


def mixed():
    count = 0
    for m in range(1, 5):
        rows = list(directions(m))
        n = factorial(m)*2**m
        assert len(rows) == n and all(sum(c) == 0 for c in zip(*rows))
        for a, b in product(range(m*m), repeat=2):
            assert m*sum(v[a]*v[b] for v in rows) == n*int(a == b)
            count += 1
    print("signed permutation covariance entries", count)
    m = 2
    bits = list(product(range(2), repeat=m))
    labels = list(product((0, 1), bits))
    directions2 = list(directions(m))
    den = 4*m
    cases = 0
    for t in product(labels, repeat=2):
        for s, x, y in product(bits, repeat=3):
            loss = (sum(s)-1)**2
            loss += sum(s[j]*sum(v != w for v, w in zip((x, y)[side], q))
                        for j, (side, q) in enumerate(t))
            correction = [x[a]*y[b]-sum(s[j]*(q[a]*y[b] if side == 0 else x[a]*q[b])
                                       for j, (side, q) in enumerate(t))
                          for a, b in product(range(m), repeat=2)]
            shifted = [den*loss+sum(v*w for v, w in zip(correction, d))
                       for d in directions2]
            assert all(z >= 0 and (z == 0) == (loss == 0) for z in shifted)
            # An identical translation excess for each word cancels upon centering.
            offset = [i % 5 for i in range(len(directions2))]
            read = [m*sum((z+e)*d[k] for z, e, d in zip(shifted, offset, directions2))
                    for k in range(m*m)]
            const = [m*sum(e*d[k] for e, d in zip(offset, directions2))
                     for k in range(m*m)]
            assert all(v-c == len(directions2)*w for v, c, w in zip(read, const, correction))
            cases += len(directions2)
    print("shifted atom checks", cases)


def level(g, k):
    # All 2n fibers at each label are equally likely.
    v = sorted((x for row in g for x in row if x), reverse=True)
    target = k*len(g[0])
    if len(v) <= target:
        return 0
    for r in range(target):
        a = F(sum(v[r:]), target-r)
        if a >= v[r]:
            assert sum(min(x, a) for x in v) == target*a
            return a
    raise AssertionError("missing threshold")


def truncate():
    rng = Random(415)
    n = 2
    cases = 0
    for p in (1, 2, 3, 4):
        for _ in range(24):
            z = [[[rng.choice((0, 0, 1, 3, 17, 103)) for y in range(n)]
                  for x in range(n)] for j in range(p)]
            g = [[F(sum(row), n) for row in list(mat)+list(zip(*mat))] for mat in z]
            levels = [(k, level(g, k)) for k in range(1, p+1)]
            for t in product(range(2*n), repeat=p):
                observed = [row[side] for row, side in zip(g, t)]
                k, a = next((k, a) for k, a in levels
                            if 2*sum(min(u, a) for u in observed) >= k*a)
                assert sum(u > a for row in g for u in row) <= k*2*n
                lost = sum(z[j][x][y] for j, x, y in product(range(p), range(n), range(n))
                           if min(g[j][x], g[j][n+y]) <= a)
                assert lost <= 4*n*n*sum(observed)
                cases += 1
    print("adaptive threshold checks", cases)


if __name__ == "__main__":
    mixed()
    truncate()
