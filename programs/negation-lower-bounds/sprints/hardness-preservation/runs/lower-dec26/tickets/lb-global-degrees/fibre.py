"""Finite checks for fibre.md. Run with python3 -B fibre.py."""
from itertools import combinations
from math import comb
from random import Random


def parameters(v, h, b):
    k = (v + 1) // 2
    m = v - k - 3*h - 2
    z0 = comb(k, 2) + h*(k-h-2) + k-3
    t0 = comb(k, 2) + (h+1)*(k-2) + h*h
    return k, m, z0, t0+2*b, t0 + m*(k-3) - 2*b


def make(v, h, b, t, j, f, bits):
    k, m, _, lo, hi = parameters(v, h, b)
    assert lo <= t <= hi and 0 <= j <= h*h and h < k-2
    assert k >= h+2 and m >= 0
    core = list(range(k))
    a, d = core[-2:]
    p, u, y = (list(range(k+i*h, k+(i+1)*h)) for i in range(3))
    p0, z = k+3*h, k+3*h+1
    w = list(range(z+1, v))
    edges = set(combinations(core, 2))
    edges.update((c, r) for c in core[h:-2] for r in p)
    edges.update((c, p0) for c in core[:k-3])
    if f:
        edges.add((p0, z))
    else:
        edges.remove((a, d))
        edges.update(((a, p0), (d, z)))
    for i in range(h):
        for l in range(h):
            if i*h + l < j:
                edges.update(((i, p[l]), (u[i], y[l])))
            else:
                edges.update(((i, y[l]), (p[l], u[i])))
    slots = [(c, r) for c in core[:k-3] for r in w]
    used = set()
    blocks = [(c, r) for c in range(0, k-4, 2) for r in w[:m-m%2:2]]
    assert len(blocks) >= b and 0 <= bits < (1 << b)
    for pos, (c, r) in enumerate(blocks[:b]):
        sign = (bits >> pos) & 1
        edges.update(((c, r+sign), (c+1, r+1-sign)))
        used.update((c+i, r+l) for i in range(2) for l in range(2))
    edges.update([e for e in slots if e not in used][:t-lo])
    assert len(edges) == t and all(0 <= i < j < v for i, j in edges)
    return edges


def observe(v, edges):
    k = (v+1)//2
    deg = [0]*v
    for i, j in edges:
        deg[i] += 1
        deg[j] += 1
    above = lambda a: sum(min(deg[i], deg[j]) >= a for i, j in edges)
    eligible = [i for i, d in enumerate(deg) if d >= k-1]
    assert len(eligible) == k
    clique = all(e in edges for e in combinations(eligible, 2))
    assert clique == (above(k-1) >= comb(k, 2))
    return deg, above(k-2), clique


def check_graphs():
    rng = Random(287)
    count = 0
    for v in (256, 257, 320, 401):
        n = comb(v, 2)
        h, b = v//64, n//64
        z0 = parameters(v, h, b)[2]
        perm = list(range(v))
        rng.shuffle(perm)
        for t in ((n+2)//3, n//2, 2*n//3):
            common = None
            for j in range(h*h+1):
                for f in (0, 1):
                    first = None
                    for bits in (0, rng.getrandbits(b)):
                        g = make(v, h, b, t, j, f, bits)
                        assert g != first
                        first = g
                        d, z, a = observe(v, g)
                        if common is None:
                            common = d
                        assert (d, z, a) == (common, z0+j, f)
                        shuffled = {tuple(sorted((perm[i], perm[l]))) for i, l in g}
                        ds, zs, ans = observe(v, shuffled)
                        assert (zs, ans) == (z, a) and [ds[i] for i in perm] == d
                        count += 1
    print("Fixed-degree witnesses and their relabellings", count)


def check_interval():
    for v in range(256, 100001):
        n = comb(v, 2)
        k, m, _, lo, hi = parameters(v, v//64, n//64)
        assert lo <= (n+2)//3 <= 2*n//3 <= hi
        assert (m//2)*((k-3)//2) >= n//64
    print("Orders checked", 100001-256)


if __name__ == "__main__":
    check_interval()
    check_graphs()
