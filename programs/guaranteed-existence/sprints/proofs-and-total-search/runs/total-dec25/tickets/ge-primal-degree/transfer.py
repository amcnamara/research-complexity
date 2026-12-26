"""Exact small-size transfer, including normalization, restriction and lifting."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations
from math import comb, factorial

from chains import (cycle, star, clean, greedy, orient, inc, plus,
                    transfer, reduce_poly)
from forest import deficit, prune, rename


def one_cycle(e):
    """A simple underlying graph with exactly one independent cycle, a triangle."""
    if not cycle(e) or any((b, a) in e for a, b in e):
        return False
    comp = {v: v for edge in e for v in edge}
    for a, b in e:
        if comp[a] != comp[b]:
            lo, hi = comp[a], comp[b]
            comp = {v: (lo if i == hi else i) for v, i in comp.items()}
    return len(e) == len(comp) - len(set(comp.values())) + 1


def frequencies(f):
    return len(f), sum(map(abs, f.values())), max(map(len, f), default=0)


def identity(labels):
    # Start with (1-A)*direct + A. A has one free label which could win,
    # one triangle, and two nearly full rows with opposite requirements.
    i, j, k, u, v, _ = labels
    a = frozenset({(i, j), (j, k), (k, i), (i, u), (j, u), (v, i), (j, v)})
    alpha = Fraction(-3, 5)
    base = deficit(labels).copy()
    base.update(star(r, labels) for r in labels)
    stars = Counter()
    triangles = Counter({a: alpha})
    for e, c in base.items():
        out = triangles if cycle(e) else stars
        plus(out, e, c)
        plus(out, e | a, -alpha*c)
    assert any(len(e) > len(labels) for e in clean(stars))
    return clean(stars), clean(triangles)


def normalize(labels):
    stars, tri = identity(labels)
    f = tri.copy()
    for i in labels:
        for e, c in tri.items():
            plus(f, e | star(i, labels), -c)
    f = clean(f)
    full = stars.copy()
    inc(full, tri)
    assert reduce_poly(full) == {frozenset(): 1}
    assert reduce_poly(f) == reduce_poly(deficit(labels))
    assert frequencies(f)[1] <= (1+len(labels))*frequencies(tri)[1]
    return f


def restrict(w, block, tail):
    order = orient(tail)
    for a, b in w:
        if a not in block and (a, b) not in order:
            return None
    return frozenset((i, j) for i, j in w if i in block and j in block)


def check_hits(labels, m, w):
    # Each class uses the fixed original matching, even when its edges die.
    n = len(labels)
    endpoints = greedy(w)
    q = len(endpoints)//2
    cnt = Counter()
    for block in combinations(labels, m):
        s = endpoints.intersection(block)
        need = frozenset(a for a, b in w if b in s and a not in endpoints)
        for tail in permutations(set(labels)-set(block)):
            x = restrict(w, block, tail)
            if x is not None:
                assert need <= set(block)
                assert cycle(x)
                assert all(a in s or b in s for a, b in x)
                cnt[s, need] += 1
    for (s, need), hits in cnt.items():
        actual = Fraction(hits, comb(n, m)*factorial(n-m))
        u = len(need)
        h = len(s)
        assert 2**q*actual <= 2**h*Fraction(m, n)**(h+u)
    return len(cnt)


@cache
def charge(labels, w, s, k):
    # Output is symmetrized in one common step after summation.
    if len(s) <= k:
        return Fraction(0), transfer(labels, w, k, s)
    g = Counter()
    constant = Fraction(0)
    for e, c in transfer(labels, w, k).items():
        val, extra = prune(e)
        constant += val*c
        inc(g, extra, c)
    return constant, clean(g)


def shrink(labels, f, m, k):
    small = tuple(range(m))
    g = Counter()
    cases = Counter()
    for block in combinations(labels, m):
        mapping = {a: i for i, a in enumerate(block)}
        for tail in permutations(set(labels)-set(block)):
            scalar = Fraction(0)
            for e, c in f.items():
                residual = restrict(e, block, tail)
                if residual is None:
                    continue
                s = frozenset(mapping[a] for a in greedy(e) if a in mapping)
                z, tri = charge(small, rename(residual, mapping), s, k)
                cases[len(s) <= k] += 1
                scalar += c*z
                inc(g, tri, c)
            assert scalar == 0
    den = comb(len(labels), m)*factorial(len(labels)-m)*factorial(m)
    out = Counter()
    for e, c in clean(g).items():
        for order in permutations(small):
            out[rename(e, order)] += c/den
    out = clean(out)
    assert all(len(e) <= m and one_cycle(e) for e in out)
    assert reduce_poly(out) == reduce_poly(deficit(small))
    return out, cases


def lift(labels, m, g):
    if len(labels) <= m:
        out = Counter()
        for e, c in g.items():
            h = restrict(e, tuple(range(len(labels))), tuple(range(len(labels), m)))
            if h is not None:
                plus(out, rename(h, labels), c)
        result = clean(out)
        assert all(one_cycle(e) and len(e) <= len(labels) for e in result)
        return result
    a, r = labels[:(len(labels)+1)//2], labels[(len(labels)+1)//2:]
    old = lift(r, m, g)
    out = old.copy()
    for i in a:
        for new, sign in ((lift(r+(i,), m, g), 1), (old, -1)):
            for e, c in new.items():
                plus(out, e | star(i, a), sign*c)
    for j in r:
        for e, c in lift(a+(j,), m, g).items():
            plus(out, e | star(j, r), c)
    return clean(out)


def adverse():
    x = tuple(range(5))
    c = frozenset({(0, 1), (1, 2), (2, 0), (0, 3)})
    proof = deficit(x).copy()
    proof[c] -= 20
    proof[c | {(1, 3)}] += 20
    proof[c | {(3, 1)}] += 20
    proof = clean(proof)
    assert reduce_poly(proof) == reduce_poly(deficit(x))
    out = Counter()
    for e, a in proof.items():
        f = restrict(e, x[:-1], (4,))
        if f is not None:
            out[f] += a
    out = clean(out)
    assert reduce_poly(out) == reduce_poly(deficit(x[:-1]))
    assert max(map(len, out)) == 5 and not all(map(one_cycle, out))
    print("arbitrary degree-five identity: restriction to four keeps degree five")


def main():
    adverse()
    n = 6
    labels = tuple(range(n))
    f = normalize(labels)
    print("normalized", frequencies(f))
    for m, k in ((4, 1), (4, 2), (5, 2), (5, 3)):
        hits = sum(check_hits(labels, m, e) for e in f)
        g, cases = shrink(labels, f, m, k)
        final = lift(labels, m, g)
        assert all(one_cycle(e) and len(e) <= n for e in final)
        assert reduce_poly(final) == reduce_poly(f)
        print("block", m, "cutoff", k, "classes", hits, "small/large",
              cases[True], cases[False], "shrink", frequencies(g), "lift", frequencies(final))
    for ell in range(2, 257):
        k = ell**2
        b = (8*(k+1))**8
        assert ell**2+3*ell+2 <= 3*k
        assert 2**4*(2*k)**2 <= b
        denom = 64*b
        m = 2**ell//denom
        if m >= 4:
            depth = ((2**ell-3)//(m-2)).bit_length()
            assert depth <= (4*denom).bit_length()
            assert (2**ell-2) <= 2**depth*(m-2)
    print("coarse charge and depth checks passed")


if __name__ == "__main__":
    main()
