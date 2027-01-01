"""Exact local controls for the dominance obstruction on the fixed mixture cone."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from random import Random


def pair_rate(h, n):
    return F(h*(h-1), n*(n-1))


def test_size(r):
    rng = Random(6400+r)
    k, b, u = 3*r, 2*r, r//2
    rest = b-u
    ell = r//4
    assert 4*ell-1 + r-ell + u-ell <= b
    lo, hi = F(4, 3*u), F(3*r-4, 3*rest)
    assert hi-lo >= F(1, 4)
    assert u*lo + rest*hi == r

    def pair_types(t):
        return (pair_rate(t, u), F(t*(r-t), u*rest), pair_rate(r-t, rest))

    # Mean of the within, crossing and outside pairs in the two layers.
    one, zero = pair_types(1), pair_types(0)
    y = tuple((4*x-z)/3 for x, z in zip(one, zero))
    assert min(y) == 0 and max(y) <= 1
    assert (u-1)*y[0]+rest*y[1] == (r-1)*lo
    assert u*y[1]+(rest-1)*y[2] == (r-1)*hi
    assert 1-u*lo+comb(u, 2)*y[0] == -F(1, 3)

    # The projected support calculations. No vertices are selected by the test.
    ij = list(combinations(range(b), 2))

    def evaluate(p, pairs):
        z = sum(p)/r
        loss = sum(p)-2*sum(pairs)/(r-1)
        assert loss >= 0
        a = [abs(x-lo*z) for x in p]
        d = [abs(x-hi*z) for x in p]
        e = sum(min(x, v) for x, v in zip(a, d))
        reserve = [4*(a[i]+a[j]) for i, j in ij]
        f = sum(max(x-v, 0) for x, v in zip(pairs, reserve))
        left = sum(a)+sum(d)+sum(max(x, v) for x, v in zip(pairs, reserve))+loss
        right = sum(max(x, v) for x, v in zip(a, d))+sum(reserve)
        assert left-right == e+f+loss
        inner = 16*r*left
        outer = max(inner, z+16*r*right)
        assert outer-inner == max(0, z-16*r*(e+f+loss))
        return z, e, f, loss, outer-inner

    p = [lo]*u+[hi]*rest
    ypairs = [y[(i >= u)+(j >= u)] for i, j in ij]
    assert evaluate(p, ypairs) == (1, 0, 0, 0, 1)
    # At the anchor all coefficients in every summand evaluate to zero.
    assert evaluate([F(0)]*b, [F(0)]*len(ij)) == (0, 0, 0, 0, 0)
    # The slopes orthogonal to y fix every coordinate modulo the anchor.
    all_edges = list(combinations(range(k), 2))
    anchor = (b, b+1)
    yy = dict(zip(ij, ypairs))
    for edge in all_edges:
        if edge == anchor:
            continue
        val = yy.get(edge, 0)
        assert val in y
        assert val-val*sum(p)/r == 0
    # Real mask laws, including partial masks, vanishing mass and asymmetric ties.
    laws = [[(1, set(range(s)))] for s in range(r+1)]
    for rep in range(25):
        masks = [set(rng.sample(range(k), r)) for _ in range(1+rep%7)]
        parts = [(rng.randrange(1, 30), m) for m in masks]
        if rep % 2:
            parts.append((10**36, set(range(b, k))))
        laws.append(parts)
    for parts in laws:
        total = sum(w for w, _ in parts)
        p = [F(sum(w for w, m in parts if i in m), total) for i in range(b)]
        pairs = [F(sum(w for w, m in parts if i in m and j in m), total)
                 for i, j in ij]
        z, e, f, loss, gap = evaluate(p, pairs)
        assert loss == sum(F(w*len(m & set(range(b)))*(r-len(m & set(range(b)))),
                              (r-1)*total) for w, m in parts)
        assert gap == 0
        for count in range(u+1):
            v = set(range(count))
            inside = sum(x for (i, j), x in zip(ij, pairs) if i in v and j in v)
            assert z - sum(p[:count]) + inside + loss >= 0
    return len(laws), len(all_edges)-1


def layers():
    # Small layer checks of transitivity bounds for nonnegative quadratic forms.
    ncases = 0
    for r in [3, 4, 5, 6]:
        bank = range(2*r)
        v = set(range(r//2))
        for h in (0, 1):
            layer = [set(a) for a in combinations(bank, r) if len(v.intersection(a)) == h]
            for target in range(r+1):
                data = [(len(a.intersection(range(r)))-target)**2 for a in layer]
                assert max(data)*len(data) <= comb(2*r, 2)*sum(data)
                ncases += len(layer)
    return ncases


if __name__ == "__main__":
    cases = [test_size(r) for r in (12, 13, 16, 24)]
    print("laws, normalized facet coordinates", tuple(map(sum, zip(*cases))))
    print("quadratic layer entries", layers())
