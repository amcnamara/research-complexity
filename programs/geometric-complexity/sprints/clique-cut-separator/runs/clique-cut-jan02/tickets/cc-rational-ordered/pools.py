"""Exact checks for the independent completion pools in pools.md."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def subsets(u, l):
    return map(frozenset, combinations(u, l))


def swap(n, l):
    """A signed change at fixed weights. Return the peak relative density."""
    triples = {(i, j): Q(0) for i, j in combinations(range(n), 2)}
    peak = Q(0)
    mass = Q(0)
    for s in subsets(range(n), l):
        # i=0 is the common label. Interchange j=1 and k=2.
        if (1 in s) == (2 in s):
            continue
        term = Q(1) if 0 in s else -Q(l-2, l-1)
        term *= (1 if 1 in s else -1)
        term /= comb(n-3, l-1-int(0 in s))
        peak = max(peak, abs(term)*comb(n, l))
        mass += term
        for e in combinations(sorted(s), 2):
            triples[e] += term
    assert mass == 0
    assert all(x == int(e == (0, 1))-int(e == (0, 2)) for e, x in triples.items())
    return peak


def inverse(mu, d):
    a = 1 / mu**6
    b = 1 / (mu-1)**6 - a
    rem = (d-mu)**6 * (a+b*d)
    return (1-rem)/(d*(d-1)), rem


def polynomial():
    cases = 0
    for a in range(12, 64, 2):
        for h in range(1, a//2+1):
            mu = a * (1-Q(h, 2*a+3))
            vals = []
            for d in range(2, a+1):
                f, rem = inverse(mu, d)
                assert 0 <= rem <= 2048 * ((d-mu)/a)**6
                vals.append(f)
                cases += 1
            for _ in range(6):
                vals = [v-u for u, v in zip(vals, vals[1:])]
            assert all(v == 0 for v in vals)
    return cases


def affected(n, l):
    """A signed 9-pair trade on the uniform 2l-layer, annihilating degree 8."""
    a = 2*l
    assert n >= 2*a >= 28
    h = set(range(7))
    terms = []
    for bits in product((0, 1), repeat=9):
        t = frozenset([j + 9*b for j, b in enumerate(bits)] + list(range(18, 18+a-9)))
        assert len(t) == a
        terms.append((t, (-1)**sum(bits)))
    return h, terms


def nonzero_bias(n, l):
    """Use exact counts for the uniform part. Only the trade needs enumeration."""
    a = 2*l
    hidden, cells = affected(n, l)
    h, m = len(hidden), n-len(hidden)
    denom = comb(n, a)
    base = Q(comb(l, 2), comb(m, 2))
    bias = {}
    good = lambda x: 4*x <= 3*l
    # The unperturbed distribution is symmetric on the complement of H.
    for e in combinations(range(h, n), 2):
        v = sum(Q(sign*comb(l, 2), comb(a-len(t & hidden), 2))
                for t, sign in cells if set(e) <= t)
        bias[e] = v / denom
        assert abs(bias[e]) < base
    assert sum(bias.values()) == 0
    size = max(map(abs, bias.values()))
    assert size > 0

    # Lower bound the normalizer of each transfer by subtracting the
    # worst possible contribution of the trade, even ignoring its signs.
    zmin = min(
        Q(sum(x*comb(h, x)*comb(m-u, a-u-x) for x in range(h+1) if good(x))
          - len(cells)*h, a*denom) for u in (3, 4)
    )
    assert zmin > 0
    peak = max(swap(d, l) for d in range(l, a+1) if good(a-d))
    factor = 2*peak * size * comb(a, 2)**2 / (comb(m, 2)*zmin)
    assert factor < 1
    # Pay -bias[e] times (e-f) averaged over every f, allowing f=e.
    for v in bias.values():
        assert v - v + sum(bias.values())/len(bias) == 0
    return size, factor


def normalizers():
    trials = 0
    for a in range(16, 50, 2):
        l = a//2
        for n in (2*a, 5*a, 101*a):
            for h in {1, l//2, l}:
                for u in (2, 3, 4):
                    pmf = {x: Q(comb(h, x)*comb(n-h-u, a-u-x), comb(n-u, a-u))
                           for x in range(h+1)}
                    p = Q(h, n)
                    assert sum(pmf.values()) == 1
                    assert sum(x*y for x, y in pmf.items() if 4*x <= 3*l) >= a*p/10
                    assert sum(y*(x-a*p)**6 for x, y in pmf.items()) <= 1000*a**3*p
                    trials += 1
    return trials


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Swap peak", max(swap(d, l) for l in range(3, 9)
                           for d in range(l+2, 2*l+1) if 4*d >= 5*l))
    print("Inverse readings", polynomial())
    print("Conditional count controls", normalizers())
    for n, l in [(28, 7), (32, 8)]:
        print("Maximum bias and correction fraction", *nonzero_bias(n, l))
