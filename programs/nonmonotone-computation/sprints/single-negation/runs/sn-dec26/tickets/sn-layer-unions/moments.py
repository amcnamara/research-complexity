"""Exact checks of the estimates in lower.md. Only the last test uses large n."""
from fractions import Fraction
from itertools import combinations, product
from math import isqrt, prod


def law(points, q, inv):
    """All independent observations, retention 1/inv, integer masses."""
    rows = []
    for values in product(range(-1, q), repeat=points):
        word = sum(1 << (i*q + v) for i, v in enumerate(values) if v >= 0)
        mass = (q*(inv-1)) ** values.count(-1)
        if mass:
            rows.append((word, mass))
    assert sum(w for _, w in rows) == (q*inv)**points
    return rows


def terms(points, q, d):
    return [sum(1 << (q*i+v) for i, v in zip(ix, vs))
            for ix in combinations(range(points), d) for vs in product(range(q), repeat=d)]


def moments(inv):
    points, q, d, h = 4, 2, 2, 4
    pool = [s for i, s in enumerate(terms(points, q, d)) if i % 4 in (0, 3)]
    size = len(pool)
    sample = law(points, q, inv)
    total = sum(w for _, w in sample)
    a = q*inv

    def project(s):
        return sum(1 << j for j in range(points) if s >> (q*j) & ((1 << q) - 1))

    def direct(xs):
        return sum(mass * prod(a**s.bit_count() * int(not s & ~z)-1 for s in xs)
                   for z, mass in sample)

    # Distinct labels at one point have no common observation but do
    # interfere. Two distinct points really are independent.
    assert direct([1, 2]) == -total
    assert direct([1, 4]) == 0

    def scan(xs):
        used = flags = 0
        weight = 1
        for s in xs:
            flags += bool(project(used) & project(s))
            weight *= a**(used & s).bit_count()
            used |= s
        assert weight == a**(d*h - used.bit_count())
        return weight, flags

    moment = isolated = 0
    for xs in product(pool, repeat=h):
        w, fwd = scan(xs)
        v, rev = scan(reversed(xs))
        assert w == v
        covered = all(any(i != j and project(s) & project(t) for j, t in enumerate(xs))
                      for i, s in enumerate(xs))
        val = direct(xs)
        assert abs(val) <= total * (2**h) * w
        if not covered:
            isolated += 1
            assert val == 0
        else:
            assert fwd + rev >= h and max(fwd, rev) >= h//2
        moment += val
    assert 0 < isolated < size**h
    hit = [(sum(not s & ~z for s in pool), mass) for z, mass in sample]
    assert sum(w * (a**d * n - size)**h for n, w in hit) == moment
    assert sum(w for n, w in hit if not n) * size**h <= moment
    print("retention", Fraction(1, inv), "tuples", size**h, "with isolation", isolated,
          "normalized fourth moment", Fraction(moment, total * size**h))


def limited_independence():
    # Uniform affine labels at three distinct points. The third point
    # is determined by the first two, unlike in the product-law check.
    q = 3
    rows = [sum(1 << (i*q + (a*i+b) % q) for i in range(q))
            for a, b in product(range(q), repeat=2)]
    for d in (1, 2):
        for t in terms(q, q, d):
            assert sum(not t & ~z for z in rows) * q**d == len(rows)
    assert sum(not (1 | 8 | 64) & ~z for z in rows) * q**3 != len(rows)
    # Thin every field graph independently in all eight ways.
    thinned = [z & sum(7 << (i*q) for i in range(q) if mask >> i & 1)
               for z in rows for mask in range(1 << q)]
    for x, y in product(terms(q, q, 1), repeat=2):
        joint = sum((6*int(bool(z & x))-1)*(6*int(bool(z & y))-1) for z in thinned)
        same = (x.bit_length()-1)//q == (y.bit_length()-1)//q
        expected = 5 if x == y else (-1 if same else 0)
        assert joint == expected * len(thinned)
    print("limited independence and thinning", len(thinned), "words with multiplicity")


def ranges():
    # L a multiple of six ensures integer scales in both choices. Keep
    # exponentially large exponents symbolic via elementary inequalities.
    count = 0
    for exponent in range(72, 601, 6):
        n = 1 << exponent
        q = 2*n
        for theta in (2, 3):
            R = 1 << (exponent//theta)
            r = isqrt(R // (256**2 * exponent))
            h = 8*r*exponent
            k = 2*r*h
            assert r >= 1 and h % 2 == 0 and 2 <= k <= n
            assert 4096*k <= R and 32*96*k < R
            assert 5*(h//2) == 20*r*exponent
            # The residual error bound is 8 * 2^(4r - 16rL).
            assert 4*r - 16*r*exponent <= -7 and Fraction(3, 62) < Fraction(1, 10)
            if theta == 2:
                assert q*R <= n*n and 32*k*R <= n
            else:
                rho = Fraction(1, 64*R)
                assert q*R/rho <= n*n and 64*k*R <= n*rho
                assert 32*R*(rho+Fraction(k, n)) <= 1
                assert 2*k*rho + Fraction(1, q) < Fraction(1, 10)
            count += 1
    print("parameter choices", count)


if __name__ == "__main__":
    for denominator in [1, 2]:
        moments(denominator)
    limited_independence()
    ranges()
