"""Ternary lines, one-label variations, and exact signed-grid probes.
No search for a cut. All tests are prescribed by the line construction.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, lcm
from random import Random

from sections import encoding


def grid(d):
    pts = list(product(range(3), repeat=d))
    s = len(pts)
    labels = dict(zip(pts, range(s)))
    color = [sum(p) % 3 for p in pts]

    def line(p, axis):
        ids = [labels[p[:axis]+(v,)+p[axis+1:]] for v in range(3)]
        return tuple(sorted(ids, key=color.__getitem__))

    star = [[line(p, axis) for axis in range(d)] for p in pts]
    all_lines = [(j, e) for i in range(s) if color[i] == 0 for j, e in enumerate(star[i])]
    assert len(all_lines) == d*s//3
    return pts, color, star, all_lines


def set_local(star, cut, e, index, bit):
    """Change only the radius-one ball of the color-zero point."""
    a, b, c = e
    if index < 2:
        first = bit if index == 0 else 1-bit
        cut[a], cut[b] = first, 1-first
        for _, _, x in star[a]:
            cut[x] = 1-first
        cut[c] = 0
        return c
    cut[b] = 1-bit
    for _, _, x in star[a]:
        cut[x] = 1
    cut[c] = bit
    return a


def fields(s, lines):
    """Here W is the mass before clearing. Work only with pair counts."""
    patterns = [(e, 3**j) for j, e in lines]
    for i in range(s):
        patterns += [((s+i,), s**4), ((s+i, s+(i+1) % s), s**4)]
    W = sum(w for _, w in patterns)
    assert W == 2*s**5+s*(s-1)//6
    pairs, to_fill = Counter(), Counter()
    both = Q(0)
    for e, w in patterns:
        for edge in combinations(sorted(e), 2):
            pairs[edge] += w
        r = s-len(e)
        for i in e:
            to_fill[i] += Q(w*r, s)
        both += Q(w*r*(r-1), s*(s-1))
    for i in range(2*s):
        for f in range(2*s, 3*s):
            pairs[i, f] = to_fill[i]
    for i, j in combinations(range(2*s, 3*s), 2):
        pairs[i, j] = both
    z = {e: Q(pairs[e], W) for e in combinations(range(3*s), 2)}
    assert sum(z.values()) == comb(s, 2)
    rho = Q(1, s**16)
    uniform = Q(s-1, 3*(3*s-1))
    positive = {e: (1-rho)*v+rho*uniform for e, v in z.items()}
    assert min(positive.values()) > 0
    for values in (z, positive):
        y = encoding(values, cancel=2**53+18)
        scale = lcm(*(v.denominator for v in values.values()))
        assert all(p-q == values[e]*scale for e, (p, q) in y.items())
        assert max(p.bit_length() for p, q in y.values()) < comb(3*s, 2)
    return W, z, positive, rho, uniform


def small_sets(s, lines):
    count = 0
    for n in range(1, min(1 << 8, s)+1):
        if comb(s, n) > 30000 or n > 4:
            break
        for subset in combinations(range(s), n):
            hits = [len(set(e).intersection(subset)) for _, e in lines]
            # Powering avoids floating point in the entropy inequality.
            assert 2**(sum(a for a in hits if a > 1)) <= n**n
            count += 1
    return count


def probe(d):
    pts, color, star, lines = grid(d)
    s = len(pts)
    W, z, positive, rho, uniform = fields(s, lines)
    small = small_sets(s, lines)
    lower = Q(1, 8*W)
    assert rho*s*s < lower and rho*s < lower
    base = [int(v == 0) for v in color]
    tests = projections = 0
    for j, e in lines:
        for index, i in enumerate(e):
            cases = []
            for bit in [0, 1]:
                cut = base.copy()
                y = set_local(star, cut, e, index, bit)
                assert cut[i] == bit and y != i
                for toggle in [0, 1]:
                    cut[y] = toggle
                    assert all(sum(cut[x] for x in L) in (1, 2) for _, L in lines)
                    number = sum(cut) + s
                    loss = 1-Q(number, 3)+comb(number, 2)*uniform
                    assert 0 < rho*loss < lower
                    mean = (3*s**5+sum(3**j0*sum(cut[x] for x in L)
                                            for j0, L in lines))/Q(W)
                    assert Q(7, 5) < (1-rho)*mean+rho*Q(number, 3) < Q(8, 5)
                    tests += 1
                cases.append(cut)
            rest = sorted(set(v for L in star[y] for v in L)-set(e))
            assert len(rest) == 2*(d-1)
            def pair(v):
                return min(v, y), max(v, y)
            for pattern in product([0, 1], repeat=len(rest)):
                inside = {i} | {x for x, flag in zip(rest, pattern) if flag}
                sums, shifts = [], []
                for cut in cases:
                    off = [x for x in range(s) if x != y and cut[x]]
                    assert sum(z[pair(x)] for x in off) == Q((s-1)//2, W)
                    c = sum(z[pair(x)] for x in off if x in inside)
                    sums.append(c)
                    # All selected markers are outside for this diagnostic.
                    shift = sum(positive[pair(x)]-z[pair(x)] for x in off if x not in inside)
                    shift += s*rho*uniform
                    assert abs(shift) < lower
                    shifts.append(shift)
                assert abs(sums[0]-sums[1]) >= 1/Q(W)
                # Necessary slope intervals for the two opposite readings.
                lo, hi = sorted(range(2), key=sums.__getitem__)
                assert sums[lo]-shifts[lo]+lower < sums[hi]-shifts[hi]-lower
                projections += 1
    print('dimension, local tests, slope pairs, entropy sets', d, tests, projections, small)


def simultaneous(d):
    pts, color, star, lines = grid(d)
    rng = Random(512)
    cut = [int(v == 0) for v in color]
    candidates = list(lines)
    rng.shuffle(candidates)
    centers = []
    toggles = []
    for _, e in candidates:
        a = e[0]
        if any(sum(x != y for x, y in zip(pts[a], pts[b])) <= 3 for b in centers):
            continue
        centers.append(a)
        y = set_local(star, cut, e, rng.randrange(3), rng.randrange(2))
        cut[y] = rng.randrange(2)
        toggles.append(y)
    assert len(set(toggles)) == len(centers) > 1
    for _, L in lines:
        assert len(set(L).intersection(toggles)) <= 1
        assert sum(cut[x] for x in L) in (1, 2)
        for x in set(L).intersection(toggles):
            assert sum(cut[v] for v in L if x != v) == 1
    print('dimension, simultaneous independent toggles, lines', d, len(centers), len(lines))


if __name__ == '__main__':
    for dimension in (2, 3, 4):
        probe(dimension)
    simultaneous(7)
