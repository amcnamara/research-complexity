"""Exact small instances of the layer arguments. No external dependencies."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def halfsets(n, k):
    return [frozenset(s) for s in combinations(range(n), k)]


def correlation():
    n = 8
    halves = halfsets(n, n//2)
    counts = Counter()
    for a, b in product(halves, repeat=2):
        val = sum((1 if i in a else -1) for i in b)
        h = len(a & b)
        assert val*val == 4*(h-n//4)**2
        counts[h] += 1
    assert counts == {i: len(halves)*comb(n//2, i)**2 for i in range(n//2+1)}

    # All distances, including a short last step, in a small repeated-block
    # embedding. Test the actual fit inequalities, not the asymptotic bound.
    cases = 0
    for l in (1, 2, 3):
        live = halfsets(4*l-1, l)
        for d in (1, 2, 3):
            n = 32*l*d
            for s in (n//8, n//4, 3*n//8-d):
                off = (4*l-1)*d
                k = n//2-l*d
                left = set(range(off, off+k))
                right = set(range(off+k-s, off+2*k-s))
                assert max(right) < n
                expand = {a: {i*d+j for i in a for j in range(d)} for a in live}
                for a, b in product(live, repeat=2):
                    h = len(a & b)
                    if h not in (0, 1):
                        continue
                    x, y = left | expand[a], right | expand[b]
                    assert len(x) == len(y) == n//2
                    assert len(x & y) == s + d*h
                    assert len(x - y) == n//2 - s - d*h
                    cases += 1
    print("balanced table", sum(counts.values()), "repeated embeddings", cases)


def pairings(vertices):
    if not vertices:
        yield ()
        return
    a, *rest = vertices
    for i, b in enumerate(rest):
        for m in pairings(rest[:i]+rest[i+1:]):
            yield ((a, b),) + m


def cuts(edge, u):
    return (edge[0] in u) != (edge[1] in u)


def eigenchecks(n, t, ms):
    # Explicitly average the operators on one product of differences per
    # degree. Test D*D f = lambda f for all adjacent layer pairs.
    us = halfsets(n, t)
    hs = list(range(1, t+1, 2))
    by_m = [{h: [] for h in hs} for _ in ms]
    by_u = [{h: [] for h in hs} for _ in us]
    total, hits, grid = Counter(), Counter(), 0
    edge = (0, 1)
    for i, u in enumerate(us):
        for j, m in enumerate(ms):
            h = sum(cuts(e, u) for e in m)
            by_m[j][h].append(i)
            by_u[i][h].append(j)
            total[h] += 1
            if edge in m and cuts(edge, u):
                hits[h] += 1
                assert sum(cuts(e, u) for e in m if e != edge) == h-1
            grid += 1
    for h in hs:
        assert F(hits[h], total[h]) == F(h, comb(n, 2))
        assert len({len(z[h]) for z in by_m}) == len({len(z[h]) for z in by_u}) == 1

    def average(x, f):
        return F(sum(f[i] for i in x), len(x))

    tests = 0
    for d in range(1, t+1):
        f = []
        for u in us:
            v = 1
            for a in range(d):
                v *= int(a in u) - int(a+t in u)
            f.append(v)
        for a, b in zip(hs, hs[1:]):
            g = [average(z[a], f)-average(z[b], f) for z in by_m]
            image = [average(z[a], g)-average(z[b], g) for z in by_u]
            value = image[f.index(1)]
            assert value >= 0 and image == [value*x for x in f]
            for m, out in zip(ms, g):
                marked = set(range(d)) | set(range(t, t+d))
                if sum(x in marked and y in marked for x, y in m) < (d+1)//2:
                    assert out == 0
            tests += len(image)
    return grid, tests


def seedcheck():
    # An edge rectangle under uniform relabeling. Its inverse edge is
    # uniform among all pairs, so count exactly without listing permutations.
    small, large, t = 8, 14, 7
    dummy = [(i, i+1) for i in range(small, large, 2)]
    ms = list(pairings(list(range(small))))
    all_edges = list(combinations(range(large), 2))
    b = 1
    q = {h: F(comb(small//2-h, b), comb(small//2, b)) for h in (1, 3)}
    bound = max(h*q[h] for h in q) / len(all_edges)
    tests = 0
    for size in range(1, small, 2):
        for v in halfsets(small, size):
            u = set(v)
            for pair in dummy[:(t-size)//2]:
                u.update(pair)
            assert len(u) == t
            for m in ms:
                padded = m + tuple(dummy)
                h = sum(cuts(e, v) for e in m)
                hits = [e for e in padded if cuts(e, u)]
                assert h == len(hits)
                masks = sum(all(not cuts(e, v) for e in j)
                            for j in combinations(m, b))
                assert F(masks, comb(len(m), b)) == q[h]
                # Conditional on a successful term, every hitting inverse
                # edge has the same mass, independent of the selected mask.
                s = F(4*(h-1)+1, 8)
                amounts = [(F(1, 8) + F(sum(cuts(f, u) for f in padded if f != e), 2))
                           * q[h] / len(all_edges) / bound for e in hits]
                assert len(set(amounts)) == 1 and sum(amounts) == s*h*q[h]/len(all_edges)/bound
                assert 0 < sum(amounts) <= s
                tests += 1
    print("padded mask and residual entries", tests)


if __name__ == "__main__":
    correlation()
    matches = list(pairings(list(range(10))))
    # Size five additionally exercises three layers outside the asymptotic
    # choice of t, testing the algebra but not the mixing bound there.
    counts = [eigenchecks(10, t, matches) for t in (3, 5)]
    print("matching entries", sum(g for g, _ in counts),
          "adjacent eigenfunction entries", sum(e for _, e in counts))
    seedcheck()
