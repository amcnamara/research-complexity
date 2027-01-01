"""Exact structural fixtures. No numerical SDP or LP oracle is used."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt

checks = Counter()
K = range(9)
PAIRS = list(combinations(K, 2))


def mask(a, b, c):
    return (1 << a) + (1 << b) + (1 << c)


def pair_array(law):
    return tuple(sum(w for A, w in law.items() if (A >> i) & (A >> j) & 1)
                 for i, j in PAIRS)


def words():
    return product(range(2), range(2), range(512))


def direct(x, A):
    s, t, bits = x
    j = (bits & A).bit_count()
    return t*(1-s)+(s-t)*j+comb(j, 2)


def read(x, y):
    # Six times the loss from the pair coordinates, independently of a law.
    s, t, bits = x
    return sum(w*(2*t*(1-s)+3*(s-t)*((bits >> i & 1)+(bits >> j & 1))
                  + 6*((bits >> i) & (bits >> j) & 1)) for w, (i, j) in zip(y, PAIRS))


def parity():
    # Two disjoint four-mask laws with identical pair moments.
    laws = [{mask(i, 2+j, 4+k): 1 for i, j, k in product(range(2), repeat=3)
             if (i+j+k) % 2 == b} for b in (0, 1)]
    assert not set(laws[0]) & set(laws[1])
    y = pair_array(laws[0])
    assert y == pair_array(laws[1])
    for x in words():
        first, second = [sum(direct(x, A) for A in law) for law in laws]
        assert 6*first == 6*second == read(x, y) >= 0
        checks["equal marginal words"] += 1


def contact():
    # A restriction to three masks and a two-vertex body. Integer rows
    # are homogeneous. Divide by total weight to recover the true law.
    A, B, C = mask(0, 1, 2), mask(1, 2, 3), mask(4, 5, 6)
    rich = 2**160
    samples = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0)]
    samples += [(rich+d, rich, rare) for d in (-1, 0, 1) for rare in (0, 1)]
    h = 13
    dilation = 6*h
    # Order the two vertices by the sign of their physical score.
    # Their undilated pair slots are minus/plus (e_01 - e_13).
    def row(a, b, c, z):
        plus = z-(a-b)
        minus = z+(a-b)
        return a, b, c+h*plus, c+h*minus, plus, minus

    table = {}
    for x in words():
        i, j, l = (direct(x, M) for M in (A, B, C))
        for sign in (1, -1):
            u = int(sign == 1)
            v = 1-u
            price = dilation-h*l
            f = (i, j, l*u, l*v, price*u, price*v)
            assert min(f) >= 0
            table[x, sign] = f
    for a, b, c in samples:
        y = pair_array({A: a, B: b, C: c})
        delta = y[PAIRS.index((0, 1))] - y[PAIRS.index((1, 3))]
        z = abs(delta)
        f = row(a, b, c, z)
        assert min(f) >= 0 and delta == a-b
        # Hits 2,1,0. The entire word loss comes from the rare third mask.
        assert read((0, 1, 3), y) == 6*c
        for x in words():
            loss = read(x, y)
            for sign in (1, -1):
                target = loss + 6*dilation*(z-sign*delta)
                value = sum(r*s for r, s in zip(f, table[x, sign], strict=True))
                assert 6*value == target
                checks["joint entries"] += 1
                checks["tied vertices"] += delta == 0
                checks["strict losers"] += sign*delta < z
                checks["zero entries"] += target == 0

    # This additional cone ray is feasible but is not a genuine mixture.
    # Contact constraints say nothing here. Any smaller dilation fails.
    ray = row(0, 0, -h, 1)
    assert min(ray) >= 0
    bad = (1, 0, C)
    assert direct(bad, C) == 6
    assert -h*direct(bad, C) + dilation-1 == -1
    for sign in (1, -1):
        assert sum(r*s for r, s in zip(ray, table[bad, sign], strict=True)) == 0


def activation():
    # One comparison cell with first-round scale one and digit t. The
    # terminal scale is zero and the only accepted bit is zero. At t=0
    # use activation one, at t=1/2 use zero. Interpolate on [0,1/2].
    for j in range(1, 201):
        t = Q(1, 2**j)
        d = min(t, 1-t)
        omega = 1-2*t
        z = 0
        assert 0 <= omega <= 1 and omega >= 1-2*d
        assert 0 <= z <= omega and z <= t and omega-z <= 1-t
        if j > 1:
            assert 1/d > 2 and omega > 0  # Zero activation would fail.
        checks["activation limits"] += 1
    # At the other digit endpoint t=1 and no deficit, activation must
    # equal one and the links leave no accepted bit.
    t, omega, z = 1, 1, 0
    assert not (omega-z <= 1-t)


def kernel():
    # Cross-check the product formula for the coefficients by recurrence.
    for m in list(range(8, 31)) + [39, 64, 101]:
        for u in [Q(1, 8), Q(4, 5), Q(1), Q(8, 5), Q(2), Q(m*m)]:
            v = 1-2*u/(m*m)
            t, w = Q(1), v
            for _ in range(1, m):
                t, w = w, 2*v*w-t
            actual = (1-w)/(2*u)
            c = Q(1)
            approx = [c]
            for j in range(1, m):
                c *= -4*u*(1-Q(j*j, m*m))/((2*j+2)*(2*j+1))
                approx.append(approx[-1]+c)
            assert approx[-1] == actual
            if u <= 2:
                assert max(approx[1], approx[3]) <= actual <= approx[2]
            assert 0 <= u*actual <= 1
            checks["kernel values"] += 1
    for k in range(9, 12001, 3):
        s = 1  # Find ceil(k^(2/3)) without floats.
        while s**3 < k*k:
            s += 1
        m = max(8, 1+isqrt(s-1))
        h = (7*k+s-1)//s
        assert (s-1)**3 < k*k <= s**3 and m*m >= s
        assert 7*k <= s*h < 7*k+s
        if s >= 11:
            assert m+3 <= s <= k-2
        checks["rounded sizes"] += 1


if __name__ == "__main__":
    parity()
    contact()
    activation()
    kernel()
    print(dict(checks))
