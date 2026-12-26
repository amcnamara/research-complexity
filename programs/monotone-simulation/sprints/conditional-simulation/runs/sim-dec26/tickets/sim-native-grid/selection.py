"""Small exact controls for correlated marks and the two incidence families."""
from itertools import product
from math import isqrt
from pathlib import Path
import runpy

# Load the local incidence file by path, avoiding collision with stdlib array.
a = runpy.run_path(str(Path(__file__).with_name("array.py")))
S, B, graph, mul = (a[k] for k in ("S", "B", "graph", "mul"))


def partitions(n):
    if n == 0:
        yield ()
        return
    for p in partitions(n - 1):
        for j in range(max(p, default=-1) + 2):
            yield p + (j,)


def bit(v):
    return 1 << v


edges = tuple(product(range(2), range(2, 4)))
incident = [sum(bit(i) for i, e in enumerate(edges) if v in e) for v in range(4)]


def marks(p):
    # s=L=2, lambda=1/16. Activate independently at 1/2, mark at q=1/16.
    d = 1 + max(p)
    denom = 2**d * 16**4
    dist = {}
    for active in range(2**d):
        for coins in range(16):
            m = sum(bit(v) for v in range(4) if active & bit(p[v]) and coins & bit(v))
            retained = sum(bit(i) for i, (v, w) in enumerate(edges)
                           if p[v] == p[w] and m & bit(v) and m & bit(w))
            key = (m, retained)
            dist[key] = dist.get(key, 0) + 15**(4 - coins.bit_count())
    assert sum(dist.values()) == denom
    for v in range(4):
        assert 32*sum(n for (m, _), n in dist.items() if m & bit(v)) == denom
    return dist, denom


def monotone():
    for code in range(2**16):
        f = tuple(bool(code & bit(x)) for x in range(16))
        if all(not f[x] or all(f[x | bit(i)] for i in range(4)) for x in range(16)):
            yield f


def check_selection():
    fs = list(monotone())
    assert len(fs) == 168
    for f in fs:
        piv = [sum(f[x] and not f[x & ~bit(i)] for i in range(4)) for x in range(16)]
        assert sum(piv) == sum(f[x]*(2*x.bit_count()-4) for x in range(16))
        assert sum(piv) <= 16*isqrt(4)
        # t=ln(4)/8. Use a rational upper bound on exp(t)=2^(1/4).
        assert 119**4 >= 2*100**4
        assert sum(119**r * 100**(4-r) for r in piv) <= 2*16*100**4
    tests = 0
    for p in partitions(4):
        dist, denom = marks(p)
        for i, (v, w) in enumerate(edges):
            keep = {(m, r): n for (m, r), n in dist.items() if r & bit(i)}
            total = sum(keep.values())
            assert 512*total == denom*(p[v] == p[w])
            if not total:
                continue
            for extra in [None] + [j for j in range(4) if p[j] != p[v]]:
                listed = incident[v] | (incident[extra] if extra is not None else 0)
                good = [(m, r) for m, r in keep if extra is None or not m & bit(extra)]
                assert 8*sum(keep[key] for key in good) >= 7*total
                assert all((r & listed) & ~incident[v] == 0 for _, r in good)
                for f in fs:
                    for x in range(16):
                        # Maximize all bits off the proposed certificate after deletion.
                        low = (x & ~bit(i)) | (15 ^ listed)
                        if not f[x] or f[low]:
                            continue
                        counted = 0
                        for (_, r), n in keep.items():
                            z = x | (r & ~incident[v])
                            counted += n*(f[z] and not f[z & ~bit(i)])
                        assert 8*counted >= 7*total
                        tests += 1
    return len(fs), tests


def geometries():
    # Verify the actual character action at q=4, not just the fiber counts.
    rows, cols, _ = graph(True)
    col = {e: j for j, h in enumerate(cols) for e in h}
    chi = lambda x: 1 - 2*(x & 1)
    entries = grams = 0
    for c, d in product(range(S), repeat=2):
        phase = [mul(c, x) ^ mul(d, mul(x, x)) for x in range(S)]
        mat = [[chi(mul(t, u)) for t in range(S)] for u in phase]
        for i, row in enumerate(rows):
            x, yz = divmod(i, B)
            y, z = divmod(yz, S)
            for e in row:
                t, ab = divmod(col[e], B)
                h, j = divmod(ab, S)
                assert chi(mul(c, h) ^ mul(d, j)) == (
                    mat[x][t] * chi(mul(c, y) ^ mul(d, z)))
                entries += 1
        for x, u in enumerate(mat):
            if c or d:
                assert phase.count(phase[x]) <= 2
            for y, v in enumerate(mat):
                assert sum(i*j for i, j in zip(u, v)) == S*(phase[x] == phase[y])
                grams += 1

    # All partitions of one complete 4 by 4 component, all integer cutoffs.
    rect = 0
    for p in partitions(2*S):
        sz = [p[:S].count(i)*p[S:].count(i) for i in set(p)]
        for cut in range(B + 1):
            assert sum(t for t in sz if t <= cut)**2 <= cut*B
            rect += 1
    return entries, grams, rect


if __name__ == "__main__":
    print("monotone tests, covered pivot checks", check_selection())
    print("character entries, Gram entries, rectangle checks", geometries())
