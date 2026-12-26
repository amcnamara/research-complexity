"""Controls for the promise polynomial and for merging activity discrepancies."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import isqrt

from masks import gram


def bits(x):
    return [1 << i for i in range(x.bit_length()) if (x >> i) & 1]


@cache
def local(t, d):
    # The normalized discrete reproducing kernel at 0, or exact NOR.
    if t <= d:
        return (Q(1),)+(Q(0),)*t
    k = [Q(0)]*(t+1)
    for i in range(d+1):
        p = gram(t, i)
        norm = sum(v*v for v in p[1:])
        k = [v + Q(w*p[0], norm) for v, w in zip(k, p)]
    assert sum(v*v for v in k[1:]) == k[0]
    return tuple(v/k[0] for v in k)


def tree(m, envelopes, degree):
    calls = []

    def build(I, family):
        if not family or not I:
            return lambda z: Q(1), 0, 1
        h = sum(i for i in bits(I) if 2*sum(bool(i & T) for T in family) > len(family))
        other = I ^ h
        children = {}
        for i in bits(other):
            next_family = tuple(T for T in family if i & T)
            if next_family:
                assert 2*len(next_family) <= len(family)
                children[i] = build(other & (i-1), next_family)

        v = local(h.bit_count(), degree)
        assert max(map(abs, v)) <= 1
        calls.append(max(map(abs, v[1:]), default=0))

        def evaluate(z):
            return v[(z & h).bit_count()]*(1-sum(
                f(z) for i, (f, _, _) in children.items() if i & z))

        d = min(h.bit_count(), degree) + max([0]+[w+1 for _, w, _ in children.values()])
        return evaluate, d, 1+sum(p for _, _, p in children.values())

    f, d, paths = build((1 << m)-1, envelopes)
    return f, d, paths, max(calls)


def cheb(x, d):
    p, q = 1, x
    for _ in range(d):
        p, q = q, 2*x*q-p
    return p


def transform(v):
    v = v.copy()
    for i in bits(len(v)-1):
        for s in range(len(v)):
            if i & s:
                v[s] -= v[s ^ i]
    return v


def check_tree():
    m = 8
    runs = 0
    # Includes a common core, chains of rare coordinates, and duplicate sets.
    families = ((15, 29, 75, 177), (31, 31, 255, 63, 0),
                (3, 12, 48, 192), (127, 191, 223, 239, 247, 251, 253, 254))
    for J, cap in product(families, (2, 4, 8)):
        f, d, paths, error = tree(m, J, cap)
        assert paths <= (m+1)**len(J).bit_length()
        vals = [f(z) for z in range(1 << m)]
        assert vals[0] == 1
        for z, v in enumerate(vals):
            assert abs(v) <= paths
            if z and any(z & T == z for T in J):
                assert abs(v) <= paths*error
                if cap == m:
                    assert v == 0
            runs += 1
        assert all(not c or s.bit_count() <= d for s, c in enumerate(transform(vals)))
    print("tree memberships", runs)
    # Rational test of a nontrivial local filter and of damping on the upper interval.
    for t, d in ((40, 12), (200, 45), (512, 64)):
        tab = local(t, d)
        assert max(map(abs, tab[1:])) < Q(1, 4)
        s = t//8
        num = cheb(Q(t+s, t-s), d)
        assert num > 16
        assert all(abs(cheb(Q(t+s-2*x, t-s), d)) <= (1 if x >= s else num)
                   for x in range(t+1))
    print("filter comparisons", 3)


def merged():
    # Two overlapping partitions, each discrepancy asks for three active groups
    # at b=2 holes. Coefficients 2 and -1 leave value 1 at full activity.
    m, b = 6, 2
    all_rows = (1 << m)-1
    lists = ((3, 12, 48), (3, 20, 40))
    terms = []
    for groups, scale in zip(lists, (2, -1)):
        values = [scale*all(g & (all_rows ^ E) for g in groups) for E in range(1 << m)]
        terms.append(transform(values))
    c = [x+y for x, y in zip(*terms)]
    pre = sum(sum(map(abs, v)) for v in terms)
    post = sum(map(abs, c))
    assert post < pre and c[0] == 1
    for a in range(1 << m):
        if a.bit_count() <= b:
            assert sum(c[S] for S in range(1 << m) if a & S == 0) == 0
    for s in range(1, m+1):
        U = [sum(g for g in G if g.bit_count() <= s) for G in lists]
        assert all(not v or S.bit_count() > s or any(S & T == S for T in U)
                   for S, v in enumerate(c))
    print("separate, merged mass", pre, post)


def scale():
    for ell in (64, 80, 128, 256, 512):
        n = 2**ell
        d = 1
        while (128*(2*d))**5 * ell**3 <= n:
            d *= 2
        # Integer bisection for the exact depth from the proof.
        lo, hi = d, 2*d
        while hi-lo > 1:
            x = (lo+hi)//2
            if (128*x)**5 * ell**3 <= n:
                lo = x
            else:
                hi = x
        assert (128*lo)**5 * ell**3 <= n < (128*hi)**5 * ell**3
        L = 8*lo*ell
        s = (32*L)**2
        assert s < n//4 and lo*(2+isqrt(18*n*s*L)) + n//32+1 <= n//4
        print("log2 n, depth, L", ell, lo, L)


if __name__ == "__main__":
    check_tree()
    merged()
    scale()
