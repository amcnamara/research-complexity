"""Exhaustive small-block tests of single draws and exact costs, Python 3."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations
from math import factorial, lcm
from anchor import ch, tr, fo, expand


def stats(f):
    return (*tr.frequencies(f), lcm(*(c.denominator for c in f.values())))


def full(v, scale):
    # I is the direct identity. Return I + scale * (tr.identity - I).
    baseline = fo.deficit(v).copy()
    baseline.update(ch.star(i, v) for i in v)
    a, t = tr.identity(v)
    ch.inc(a, t)
    start = Counter()
    ch.inc(start, a, scale)
    ch.inc(start, baseline, 1-scale)
    start = ch.clean(start)
    assert ch.reduce_poly(start) == {ch.EMPTY: 1}
    tri = Counter({e: c for e, c in start.items() if ch.cycle(e)})
    guarded = tri.copy()
    for e, c in tri.items():
        for i in v:
            ch.plus(guarded, e | ch.star(i, v), -c)
    guarded = ch.clean(guarded)
    assert ch.reduce_poly(guarded) == ch.reduce_poly(fo.deficit(v))
    assert all(ch.cycle(e) for e in guarded)
    assert all(a <= (1+len(v))*b for a, b in zip(stats(guarded)[:2], stats(tri)[:2]))
    print("scale", scale, "whole", stats(start), "guarded", stats(guarded))
    return guarded


@cache
def entry(v, w, anchor, s):
    return expand(v, w, anchor, s)


@cache
def lift(v, m, frozen):
    f = Counter(dict(frozen))
    g = tr.lift(v, m, f)
    assert all(tr.one_cycle(e) and len(e) <= len(v) for e in g)
    assert ch.reduce_poly(g) == ch.reduce_poly(fo.deficit(v))
    g.update(ch.star(i, v) for i in v)
    assert ch.reduce_poly(g) == {ch.EMPTY: 1}
    return stats(g)


def test(scale):
    v = tuple(range(6))
    b = tuple(range(4))
    f = full(v, scale)
    den = stats(f)[-1]
    assert den == (1 if scale == 5 else 5)
    hits = sum(tr.check_hits(v, len(b), e) for e in f)
    charges, results, coverage = [], Counter(), Counter()
    target = ch.reduce_poly(fo.deficit(b))
    for block in combinations(v, len(b)):
        names = {i: z for z, i in enumerate(block)}
        for tail in permutations(set(v)-set(block)):
            live = []
            for e, c in f.items():
                residual = tr.restrict(e, block, tail)
                if residual is None:
                    continue
                s = frozenset(names[a] for a in ch.greedy(e) if a in names)
                live.append((fo.rename(residual, names), s, c))
            coverage[max(len(s) for _, s, _ in live)] += 1
            for anchor in ch.orientations(b):
                out = Counter()
                copies = mass = events = 0
                for residual, s, c in live:
                    terms, records, units = entry(b, residual, anchor, s)
                    ch.inc(out, terms, c)
                    copies += units
                    mass += abs(c)*units
                    events += records
                out = ch.clean(out)
                j, cost, d, divisor = stats(out)
                assert j <= copies and cost <= mass and d <= len(b)
                assert den % divisor == 0
                assert all(tr.one_cycle(e) for e in out)
                assert ch.reduce_poly(out) == target
                end = lift(v, len(b), frozenset(out.items()))
                assert end[0] <= len(v) + 3*len(v)*copies
                assert end[1] <= len(v) + 3*len(v)*mass
                assert den % end[-1] == 0 and end[2] == len(v)
                results[end] += 1
                charges.append((copies, mass, events))
    assert sum(results.values()) == 1920
    avgs = [Fraction(sum(row), len(row)) for row in zip(*charges)]
    jointly = sum(a <= 2*avgs[0] and b <= 2*avgs[1] for a, b, _ in charges)
    assert jointly
    print("classes", hits, "max h", dict(coverage), "draws", len(charges),
          "both within twice mean", jointly)
    for key, row, avg in zip(("copies", "mass", "records"), zip(*charges), avgs):
        print(key, min(row), str(avg), max(row))
    print("final", len(results), "cost profiles", min(results), max(results),
          "mass range", min(k[1] for k in results), max(k[1] for k in results))


def parameters():
    used = 0
    for ell in range(2, 257):
        z = ell.bit_length()
        k = (ell**2+z-1)//z
        b = (8*(k+1))**8
        n = 2**ell
        m = n//(64*b)
        if m < 4:
            continue
        used += 1
        depth = ((n-3)//(m-2)).bit_length()
        assert (n-2) <= (2**depth)*(m-2)
        assert (4*(n+2*(3*n)**ell)).bit_length() <= (b.bit_length()-1)*(k+1)
        for h in (2, 3, ell):
            assert 8**h * (2*h)**2 * 2 * factorial(2*h) <= b**h
    print("dyadic parameters in range", used)


if __name__ == "__main__":
    test(5)
    test(1)
    parameters()
