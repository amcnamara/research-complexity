"""Exact adverse checks. Run with python3 -B adverse.py, without -O."""

from fractions import Fraction as F
from itertools import permutations, product
from math import isqrt, prod


def block(b, delta):
    # Collect coefficients in the full multilinear basis. Also evaluate
    # the nonnegative expression directly at heterogeneous entries.
    words = range(1 << b)
    coeff = [F(0)] * len(words)
    pairs = [(9, 9), (13, 0), (11, 2), (7, 6), (5, 3), (2, 1)]
    cases = [[pairs[i % len(pairs)] for i in range(b)],
             [(0, 0)] + [pairs[(i + 2) % len(pairs)] for i in range(1, b)]]
    values = [F(0)] * len(cases)
    for mask in words:
        k = mask.bit_count()
        if k % 2:
            continue
        free = [i for i in range(b) if not mask & (1 << i)]
        share = delta / (k + 1)
        reserve = 1 - len(free) * share
        assert reserve >= 0 and share >= 0
        weight = delta**k
        coeff[mask] += weight * reserve
        for i in free:
            coeff[mask] += weight * share
            coeff[mask | (1 << i)] -= weight * share
        for j, entries in enumerate(cases):
            factors = [ab[(mask >> i) & 1] for i, ab in enumerate(entries)]
            subtotal = reserve * prod(factors)
            for i in free:
                a, bval = entries[i]
                subtotal += share * (a - bval) * prod(factors[:i] + factors[i+1:])
            values[j] += weight * subtotal
    assert coeff == [(-delta)**s.bit_count() for s in words]
    for entries, value in zip(cases, values):
        assert value == prod(a - delta * z for a, z in entries)
    return len(words)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def cube(n):
    return list(product((-1, 1), repeat=n))


def laws(weights):
    v = tuple(F(w, sum(weights)) for w in weights)
    assert max(v) < F(1, 2) and min(v) >= 0
    words = cube(len(v))
    assert all(dot(x, v) for x in words)
    wins = [x for x in words if dot(x, v) > 0]
    low = dict.fromkeys(wins, F(0))
    for i, w in enumerate(v):
        if w:
            x = next(x for x in wins if x[i] == 1 and dot(x, v) < 2*w)
            y = tuple(a if j == i else -a for j, a in enumerate(x))
            low[x] += w/2
            low[y] += w/2
    high = low.copy()
    for i, w in enumerate(v):
        for x, mass in list(high.items()):
            if x[i] == -1:
                y = x[:i] + (1,) + x[i+1:]
                share = mass * w/(1-w)
                high[x] -= share
                high[y] += share
    for law, scale in [(low, 1), (high, 2)]:
        assert min(law.values()) >= 0 and sum(law.values()) == 1
        for i, w in enumerate(v):
            assert sum(law[x]*x[i] for x in wins) == scale*w
    for y in wins:
        dist = {x: (len(v) + dot(x, y))//2 for x in wins}
        plus = F(4, len(v))*sum(low[x]*dist[x] for x in wins)
        minus = F(2, len(v))*sum(high[x]*dist[x] for x in wins)
        assert plus <= 3 and plus - minus == 1
    return v, wins, low, high


def congruence(weights):
    v, wins, low, high = laws(weights)
    c, q = len(v)-2, dot(v, v)
    # Rational secants R=1+t*a near 1 and the limiting slope, respectively.
    cap = 1 + q/c
    scale = 2**48
    below = F(isqrt((cap.numerator*scale**2-1)//cap.denominator), scale)
    for large, t in [(False, 1 + q/(scale*c)), (True, below)]:
        assert 1 < t and t*t < cap
        a = 2*(t-1)/(cap-t*t)
        R = 1 + t*a
        h = c*(R*R-1)
        assert h > 10**20 if large else 0 < h < F(1, 10**10)
        B = a/(c*R)
        D = a*B/(R+1+a)
        U = {}
        for x in wins:
            m, ell = a-B*dot(x, v), a-D*dot(x, v)
            assert 2*m >= ell >= m >= 0
            U[x] = [int(i == x)+(2*m-ell)*low[i]+(ell-m)*high[i] for i in wins]
            assert min(U[x]) >= 0
        cols = [[c + dot(i, j) for i in wins] for j in wins]
        for x in wins:
            row = [dot(U[x], col) for col in cols]
            for y in wins:
                assert dot(row, U[y]) == c + h + dot(x, y)
    return 2*len(wins)**2


def small_cases():
    words = cube(3)
    wins = [x for x in words if sum(x) > 0]
    assert len(wins) == 4
    for c in [1, 3, 10**25]:
        H = [[c + dot(x, y) for y in wins] for x in wins]
        det = 0
        for perm in permutations(range(4)):
            inv = sum(perm[i] > perm[j] for j in range(4) for i in range(j))
            det += (-1)**inv * prod(H[i][perm[i]] for i in range(4))
        assert det == 64*c
    for accept, avg in [(lambda x: prod(x) == 1, F(3, 2)), (lambda x: x[0] == 1, F(2))]:
        rows = [x for x in words if accept(x)]
        for y in words:
            if not accept(y):
                dist = [(3 - dot(x, y))//2 for x in rows]
                assert F(sum(dist), len(rows)) == avg
                for e in [F(1), F(1, 3), F(-17)]:
                    old = [d-e for d in dist]
                    lower = F(-10**25)
                    extra = (e-lower)/(avg-e) * sum(old)/len(rows)
                    assert [z+extra for z in old] == [d-lower for d in dist]


def remainder(n, p):
    # Test the integer cost before taking a root at the largest side budget.
    width, m = 2*n+1, 2**(n-1)
    lengths = [min(n, p-i) for i in range(0, p, n)]
    assert sum(lengths) == p and min(lengths) > 0
    cost = prod(width**b + b*m*width**(b-1) for b in lengths)
    assert cost <= width**p * 2**(n*((p+n-1)//n))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    count = 0
    for b in range(1, 11):
        for delta in [F(0), F(1, 2**120), F(1, b)]:
            count += block(b, delta)
        assert 1 - b*(F(1, b) + F(1, 2**120)) < 0
    print("multilinear coefficients:", count)
    samples = [(1, 1, 1, 0), (10**6, 10**6-1, 2, 0),
               (1, 1, 1, 1, 1), (5, 4, 3, 2, 1)]
    print("exact entries of symmetric products:", sum(map(congruence, samples)))
    small_cases()
    for n in range(3, 18):
        for p in range(1, 3*n+2):
            remainder(n, p)
    print("majority determinant, parity, dictator and remainder checks passed")
