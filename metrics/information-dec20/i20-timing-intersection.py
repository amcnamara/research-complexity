"""Diagnostic checks for the degraded type ladder. Stdlib Python 3.13."""
from fractions import Fraction as Q
from itertools import product
from math import fsum, log2
from collections import defaultdict


def h(x):
    if x in (0, 1):
        return 0.0
    return -x*log2(x)-(1-x)*log2(1-x)


def price(a, g, d):
    """I(S;K_d | A) at fair membership."""
    assert 0 <= a <= 1 and 0 <= g <= 1 and 0 <= d <= 1
    return (fsum((x+y)*h((x+y*d)/(x+y))
                 for x, y in ((a, g), (1-a, 1-g)) if x+y)-h(d))/2


def slope(a, g, d):
    return fsum(y*log2(1+x/(d*y)) for x, y in ((a, g), (1-a, 1-g)) if y)/2


def ladder(k, cells=200, b=2**32):
    # Limit in block length at this fixed b. Each arm skips a closed interval.
    c = Q(1, 2)
    m = b**3
    L = cells*(2*k+1)
    d = [1-(1-c)*j/L for j in range(L+1)]
    laws = [(c/z/b**2, c/z) for z in d[1:]]
    levels = [min(1, z+Q(1, b)+Q(6, m)/g) for z, (_, g) in zip(d[1:], laws)]
    for (a, g), z, w in zip(laws, d[1:], levels):
        assert m*(a+(1-a)*(1+b)+g*w) <= 6+m*(1+b+c)
        assert g*z == c and b*a == g/b
    lower = fsum(price(*p, z)-price(*q, z) for p, q, z in
                 zip(laws, laws[1:]+[(0, 1)], levels))
    shifted = fsum(price(*p, z)-price(*p, w)
                   for p, z, w in zip(laws, levels, [1]+levels))
    assert abs(shifted-lower) < 1e-11
    bounds = []
    for j in range(k):
        lo = d[(2*j+2)*cells]
        hi = d[(2*j+1)*cells]
        cost = h(1/(2*b))+(1-c)*log2(1+1/(b*c))/2
        for left, right in zip(d[1:], d):
            g = c/(lo if lo <= right <= hi else right)
            cost += price(0, g, left)-price(0, g, right)
        bounds.append(cost)
    print(f'{k=} {L=} max upper {max(bounds):.9f} lower {lower:.9f}')
    assert max(bounds) < lower


def entropy(law, fields):
    masses = defaultdict(Q)
    for row, p in law:
        masses[tuple(row[i] for i in fields)] += p
    return -fsum(p*log2(p) for p in masses.values() if p)


def info(law, u, v, w):
    return (entropy(law, u+w)+entropy(law, v+w)
            -entropy(law, u+v+w)-entropy(law, w))


def block(n, mode):
    """Fixed-weight S, A2 with thinning to A1, stochastic J."""
    words = list(product((0, 1), repeat=n))
    ss = [s for s in words if sum(s) == n//2]
    law = []
    for s, y, x in product(ss, words, words):
        p = Q(1, len(ss))
        for bit, fine, coarse in zip(s, y, x):
            q = Q(1 if bit else 3, 4)
            p *= (q if fine else 1-q)
            p *= Q(1, 2) if fine else 1-coarse
        if not p:
            continue
        q = Q((sum((mode >> i & 1)*v for i, v in enumerate(s)) % 3)+1, 4)
        for j in (0, 1):
            law.append((x+y+s+(j,), p*(q if j else 1-q)))
    assert sum(p for _, p in law) == 1
    x, y, s = [tuple(range(i*n, (i+1)*n)) for i in range(3)]
    j = (3*n,)
    total = info(law, j, s, ())
    layers = info(law, j, x, ())
    for weak, strong in ((x, y), (y, s)):
        z = info(law, j, strong, weak)
        layers += z
        local = sum(info(law, (v,), j+weak[:i]+weak[i+1:], (weak[i],))
                    for i, v in enumerate(strong))
        penalty = n*h((n//2)/n)-log2(len(ss))
        assert local <= z+penalty+1e-10
    assert abs(layers-total) < 1e-10


if __name__ == '__main__':
    for k in (3, 4, 8):
        ladder(k)
    for a, g, z in product(range(9), range(9), range(1, 9)):
        y = z/10
        diff = (price(a/8, g/8, y-1e-6)-price(a/8, g/8, y+1e-6))/2e-6
        assert abs(diff-slope(a/8, g/8, y)) < 1e-8
    for n in (2, 3, 4):
        for mode in range(2**n):
            block(n, mode)
    print("648 derivative tests and 28 fixed-weight block decompositions passed")
