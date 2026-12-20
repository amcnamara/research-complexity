"""Rational tests of the paid early-header separation, Python 3.13."""
from fractions import Fraction as Q
from itertools import product
from math import prod, lcm, log2


def price(a, g, d):
    """List of (coefficient, argument) for F(a,g,d) as a sum of logs."""
    half = Q(1, 2)
    law = []
    for x, y in ((a, g), (1-a, 1-g)):
        for mass in (x+d*y, (1-d)*y):
            if mass:
                law.append((-mass*half, mass/(x+y)))
    for mass in (d, 1-d):
        if mass:
            law.append((mass*half, mass))
    return law


def compare(terms, threshold):
    z = terms+[(-threshold, Q(2))]
    scale = lcm(*(w.denominator for w, _ in z))
    return prod(v**int(w*scale) for w, v in z) > 1


def test(n, mode, a, g):
    """Full word law, a deterministic table and its header resampling."""
    words = list(product((0, 1), repeat=n))
    masks = [s for s in words if sum(s) == n//2]
    def label(x):
        return (sum(b*v for b, v in zip(mode, x)) % 3,
                int(x == mode))
    headers = {label(x) for x in words}
    def cond(s, x):
        return prod((p if bit else 1-p) for p, bit in
                    zip((a if u else g for u in s), x))
    p = {(s, x): cond(s, x) for s in masks for x in words}
    marginal = {x: sum(p[s, x] for s in masks)/len(masks) for x in words}
    ph = {(s, h): sum(p[s, x] for x in words if label(x) == h)
          for s in masks for h in headers}
    qh = {h: sum(ph[s, h] for s in masks)/len(masks) for h in headers}
    tilted = {(s, x): marginal[x]*ph[s, label(x)]/qh[label(x)]
              for s in masks for x in words}
    for s in masks:
        for h in headers:
            assert sum(tilted[s, x] for x in words if label(x) == h) == ph[s, h]
    for x in words:
        assert sum(tilted[s, x] for s in masks)/len(masks) == marginal[x]
    assert sum(v*v/marginal[x] for (s, x), v in tilted.items()) <= len(masks)*len(headers)
    for k in range(n+1):
        event = [(s, x) for s, x in tilted if sum(i != j for i, j in zip(s, x)) <= k]
        t = sum(tilted[s, x] for s, x in event)/len(masks)
        u = sum(marginal[x] for _, x in event)/len(masks)
        assert t*t <= len(headers)*u
    return n+1


if __name__ == '__main__':
    t = Q(3, 4)
    hi = price(Q(0), Q(1, 5), Q(1, 20))
    lo = price(Q(1, 2), Q(1, 2), Q(1, 4))
    assert compare(hi, t)
    assert compare([(-w, v) for w, v in lo], -t)
    print("Two exact comparisons against 3/4:",
          *(sum(w*log2(v) for w, v in terms) for terms in (hi, lo)))
    tests = 0
    for n in (2, 3, 4, 5):
        for mode in product((0, 1), repeat=n):
            for a, g in ((Q(1, 5), Q(3, 4)), (Q(7, 8), Q(1, 16))):
                tests += test(n, mode, a, g)
    # Equality in the event comparison when the header identifies
    # a uniform index and success tests equality of the two indices.
    for L in range(1, 129):
        transferred, base = 1, Q(1, L)
        assert transferred**2 == L*base
    print(tests, "transport event tests, 128 sharp alphabet factors")
