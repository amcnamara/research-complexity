"""Integer comparisons of marked amplitudes and rational corner channels."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random


EVEN = (0, 3, 5, 6)
BLANK = -1


def kernel(h):
    # Weights are 2^(8h), so every full-cube blank has rational probability.
    t = min(h)
    excess = [v - t for v in h]
    den = 1 << (8 * sum(excess))
    rows = {}
    exponent = []
    for y in range(8):
        v = [(2 - (x ^ y).bit_count())**2 for x in EVEN]
        power = 2 * sum(a*b for a, b in zip(v, excess))
        exponent.append(power)
        blank = den >> power
        row = {BLANK: blank}
        if y in EVEN:
            assert blank * (1 << (8 * h[EVEN.index(y)])) == den * (1 << (8*t))
            row[y] = den - blank
        assert 0 < sum(row.values()) <= den
        rows[y] = row
    # No cubical third-order term in log blank probability.
    assert sum(exponent[y] * (-1)**y.bit_count() for y in range(8)) == 0
    return rows, den


def check_marks(rng, heights, extremal):
    n = len(heights)
    rows, den = zip(*(kernel(h) for h in heights))
    den = prod(den)
    weight = [dict(zip(EVEN, (1 << (4*v) for v in h))) for h in heights]
    coeff = []
    for w in weight:
        t = min(w.values())**2
        coeff.append({BLANK: 3*t, **{x: w[x]**2-t for x in EVEN}})
    omit = [min(w, key=w.get) for w in weight]
    lin = [1 << i for i in range(3*n)]
    quad = [i | j for i, j in combinations(lin, 2)]
    terms = [(i, rng.choice((-19, -1, 2, 7))) for i in lin + quad]
    mass, amp = Counter(), Counter()
    z = total = 0
    for y in product(range(8), repeat=n):
        x = sum(v << (3*i) for i, v in enumerate(y))
        root = prod(w.get(v, 0) for w, v in zip(weight, y))
        if extremal:
            a = root * int(all(v != o for v, o in zip(y, omit)))
        else:
            a = 1 << sum((19 + j if x & i == i else 19) for i, j in terms)
        z += a*a
        total += a*root
        for row in product(*(r[v].items() for r, v in zip(rows, y))):
            label, prob = zip(*row)
            b = prod(prob)
            mass[label] += a*a*b
            amp[label] += a*root*b
    assert sum(mass.values()) <= den*z
    assert sum(amp.values()) == den*total
    for label, b in amp.items():
        cost = prod(c[v] for c, v in zip(coeff, label))
        assert b*b <= mass[label]*cost*den
    bound = prod(sum(c.values()) for c in coeff)
    assert total*total <= z*bound
    if extremal:
        assert total*total == z*bound
    return len(mass)


def corner(p):
    assert sum(p) == 1
    if min(p) == 0:
        return p, tuple(F(int(v != 0)) for v in p)
    # Saturate all remaining entries above the current common level.
    heavy = set()
    while True:
        t = (F(1) - sum(p[i] for i in heavy))/(3-len(heavy))
        extra = {i for i, v in enumerate(p) if v > t} - heavy
        if not extra:
            break
        heavy.update(extra)
        assert len(heavy) < 3
    w = tuple(max(v, t) for v in p)
    x = tuple(v/u for v, u in zip(p, w))
    assert sum(x) == 3 and sum(w) - min(w) == 1
    omit = [1-u for u in x]
    assert sum(omit) == 1
    for j, a in enumerate(omit):
        if a:
            assert sum(w) - w[j] == 1
    for i in range(4):
        assert sum(a*w[i] for j, a in enumerate(omit) if i != j) == p[i]
        assert w[i]*x[i] == p[i]
    return w, x


def check_product():
    sites = [(6, 2, 1, 1), (42, 38, 11, 9), (8, 5, 0, 4)]
    p = [tuple(F(v, sum(site)) for v in site) for site in sites]
    w, x = zip(*(corner(site) for site in p))
    hits = 0
    for word in product(range(4), repeat=len(p)):
        prob = prod(site[j] for site, j in zip(p, word))
        if not prob:
            continue
        hit = prod(site[j] for site, j in zip(x, word))
        value = prod(site[j] for site, j in zip(w, word))
        assert prob == hit * value
        assert hit*value**2 - prob**2 == prob**2 * (1/hit-1)
        hits += 1
    return hits


def main():
    rng = Random(739015)
    cases = [(1, 1, 1, 1), (5, 1, 1, 1), (4, 3, 2, 2), (0, 1, 3, 2)]
    laws = patterns = 0
    for n in range(1, 4):
        for h in product(cases, repeat=n):
            for extremal in (False, True):
                patterns += check_marks(rng, h, extremal)
                laws += 1
    counts = Counter()
    for a, b, c in combinations(range(19), 3):
        p = tuple(F(v, 16) for v in (a, b-a-1, c-b-1, 18-c))
        _, x = corner(p)
        key = "boundary" if min(p) == 0 else "saturated " + str(x.count(1))
        counts[key] += 1
    print(laws, "laws,", patterns, "mark patterns")
    print(sum(counts.values()), "corner cases", dict(sorted(counts.items())))
    print(check_product(), "positive words of unequal product")


if __name__ == "__main__":
    main()
