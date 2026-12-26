"""Direct exact tests of the moving integral, including every outside mask orbit."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement, product
from math import comb, factorial, prod


def elementary(values):
    out = [1] + [0]*len(values)
    for x in values:
        for i in range(len(values), 0, -1):
            out[i] += x*out[i-1]
    return out


def beta(n, d):
    return F(comb(n+d-2, d-1), n*n*2**(n+d-2))


def integral(n, d):
    return sum(F(comb(n, k), d*comb(d+k, k)) for k in range(n+1))


def tail(n, d, r):
    m = n+d
    return sum(comb(m, k)*(1-r)**k*r**(m-k) for k in range(n+1))


def numerator(counts, r):
    """Atom times m! (n*denominator(r))^m, obtained before differentiation."""
    n, m = len(counts), sum(counts)
    a, base = r.numerator, n*r.denominator
    return comb(m, n)*(m-n)*sum(
        (-1)**(n-k)*factorial(m-k-1)*value * a**(m-k)*base**k
        for k, value in enumerate(elementary(counts)))


def check(n, d, r=None):
    m, t, N = n+d, d-1, n+d-2
    r = max(F(n, m), F(1, 2)) if r is None else r
    base = n*r.denominator
    scale = factorial(m)*base**m
    holes = range(n)
    weights = {w: numerator([w.count(j) for j in holes], r)
               for w in product(holes, repeat=m)}
    mass = tail(n, d, r)
    assert sum(weights.values()) == mass*scale
    half = tail(n, d, F(1, 2))
    assert mass >= half
    price = n*n*m*integral(n, d)
    assert beta(n, d)*price == F(4*n, m-1)*half
    upper = (m+n*comb(m, 2)+m*comb(n, 2))*integral(n, d)
    assert upper <= 2*price or m > 3*n
    # A test distinguishing the raw measure from a tight extension.
    if n >= 2 and d >= 2 and r < 1:
        assert sum(weight for w, weight in weights.items() if w[:2] == (0, 0)) != 0

    sets = [tuple(j for j in holes if mask >> j & 1) for mask in range(2**n)]
    rows = []
    for mask, allowed in enumerate(sets):
        v = 2*r.numerator*len(allowed)
        rows.append([2*base*(j in allowed)-v for j in holes]+[v])
        assert sum(x*x for x in rows[-1][:-1])+d*v*v <= m*base*base

    @cache
    def permanent(masks, slots):
        if not slots:
            return 1
        row = rows[masks[0]]
        return sum(row[j]*permanent(masks[1:], slots[:i]+slots[i+1:])
                   for i, j in enumerate(slots) if row[j])

    factor = beta(n, d)*scale/(factorial(N)*base**N)
    boxes = peak = 0
    for masks in combinations_with_replacement(range(2**n), N):
        boxes += 1
        if masks and masks[0] == 0:
            continue
        raw = sum(weights[0, 0, *w] for w in product(*(sets[k] for k in masks)))
        B = [permanent(masks, tuple(k for k in holes if k != j)+(n,)*t) for j in holes]
        D = permanent(masks, tuple(holes)+(n,)*(t-1)) if t else 0
        target = 2*r*B[0] + r*r*(t*D-sum(B))/n
        assert raw == factor*target
        peak = max(peak, abs(raw))
    assert boxes == comb(2**n+N-1, N)
    value = mass*scale/peak
    assert price <= 72*value and value <= upper
    assert value <= n*comb(m, 2)*integral(n-1, d)
    print(f"n={n} d={d} r={r} maps={n**m} boxes={boxes} "
          f"mass={mass} peak={F(peak, scale)} objective/price={float(value/price):.6f}")


if __name__ == "__main__":
    for pair in ((1, 1), (1, 4), (2, 1), (2, 2), (2, 6),
                 (3, 2), (3, 3), (3, 4), (4, 4)):
        check(*pair)
