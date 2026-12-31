"""Finite exact challenges for both one-price transfers. Standard library only."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def dot(v, w):
    return sum(x * y for x, y in zip(v, w, strict=True))


def roots_poly(roots):
    """Increasing coefficients of a monic polynomial."""
    p = [1]
    for t in roots:
        p = [y - t * x for x, y in zip(p + [0], [0] + p, strict=True)]
    return p


def dual_tests(ts):
    # Flatten matrices in order 00,01,10,11. A column D_t is
    # (1,t,t^3,t^2). Polynomials of degree <4 vanishing on ts
    # are exactly multiples of the monic product below.
    p = roots_poly(ts)
    for j in range(4 - len(ts)):
        a, b, c, d = [0] * j + p + [0] * (4 - len(p) - j)
        yield a, b, d, c


def outer(a, z):
    return tuple(x * y for x in a for y in z)


def dense_test():
    bank = {t: (1, t, t**3, t**2) for t in range(2, 10)}
    assert len(bank) == 2**3
    # The same query (1,1) is not proportional to either column
    # of any dictionary matrix.
    assert all(a != c and b != d for a, b, c, d in bank.values())
    queries = list(product(range(16), repeat=2))
    records = []
    bad = set()
    for k in range(9):
        for ts in combinations(bank, k):
            tests = list(dual_tests(ts))
            assert all(dot(h, bank[t]) == 0 for h in tests for t in ts)
            for a in queries:
                pairs = [(dot(h, outer(a, (1, 0))), dot(h, outer(a, (0, 1))))
                         for h in tests]
                records.append((a, k, pairs))
                # For each nonzero equation, avoid every possible integer
                # root at z = (1, r). This overestimates the bad set.
                for x, y in pairs:
                    if y and x % y == 0:
                        bad.add(-x // y)
    r = next(x for x in range(1, len(bad) + 2) if x not in bad)
    costs = {a: 9 for a in queries}
    for a, k, pairs in records:
        simultaneous = all(x == 0 and y == 0 for x, y in pairs)
        scalar = all(x + r * y == 0 for x, y in pairs)
        assert simultaneous == scalar
        if scalar:
            costs[a] = min(costs[a], k)
    assert costs[0, 0] == 0 and max(costs.values()) == 4

    # The same four readings recover every output, with cancellations.
    # Coefficient of D_t is found by pairing with its dual Lagrange polynomial.
    S = tuple(bank)[:4]
    dual = []
    for t in S:
        others = tuple(v for v in S if v != t)
        x, y, w, z = roots_poly(others)
        den = prod(t - v for v in others)
        dual.append(tuple(Fraction(c, den) for c in (x, y, z, w)))
    for a in queries:
        for z in ((1, 0), (0, 1)):
            target = outer(a, z)
            coeff = [dot(h, target) for h in dual]
            got = tuple(dot(coeff, col) for col in zip(*(bank[t] for t in S)))
            assert got == target
            if a == (1, 1):
                assert all(coeff)
    print("dense dictionary:", len(records), "query/list pairs, z =", (1, r),
          "worst minimum", max(costs.values()))
    return (1, r), dual, [bank[t] for t in S]


def restriction(z, dual, cols):
    # Use the unnormalized price with c = 1 + ||z||_1.
    # Residual coordinates are x0,x1,x0x1, x0U,x1U, y0U,y1U
    # and the four mixed coefficients. The anchor is -U^2.
    def coefficients(a, z, c):
        l, h = a
        return [-c*l*l, -c*h*h, -2*c*l*h, 2*c*l, 2*c*h, -z[0], -z[1],
                *(dot(v, outer(a, z)) for v in dual)]

    queries = list(product(range(16), repeat=2))
    scale = 1 + max(sum(map(abs, coefficients(a, v, 1))) for a in queries
                    for v in ((1, 0), (0, 1), (-1, 0), (0, -1)))
    c = 1 + sum(map(abs, z))
    count = 0
    for a in queries:
        beta = coefficients(a, z, c)
        # Coefficients on p ± M v_i, plus the anchor p.
        amounts = [abs(b) / Fraction(scale) for b in beta]
        anchor = c - sum(amounts)
        assert anchor > 0
        recovered = [d * scale * (1 if b > 0 else -1)
                     for d, b in zip(amounts, beta, strict=True)]
        assert recovered == beta
        mixed = tuple(dot(recovered[7:], col) for col in zip(*cols))
        assert mixed == outer(a, z)
        for x, y in product(product(range(2), repeat=2), repeat=2):
            winners = []
            for U in range(32):
                vals = (*x, x[0]*x[1], x[0]*U, x[1]*U, y[0]*U, y[1]*U)
                score = (-(anchor + sum(amounts))*U*U + dot(recovered[:7], vals)
                         + dot(mixed, outer(x, y)))
                d = dot(a, x) - U
                assert score == -c*d*d + d*dot(z, y)
                assert score == 0 or score <= -1
                if score == 0:
                    winners.append(U)
                count += 1
            assert winners == [dot(a, x)]
    print("restriction:", count, "word scores, scale", scale)
    contrasts(queries, coefficients, cols, scale)


def independent(rows):
    pivots = {}
    for row in rows:
        x = list(map(Fraction, row))
        for j, v in pivots.items():
            if x[j]:
                x = [a - x[j] * b for a, b in zip(x, v, strict=True)]
        assert any(x)
        j = next(i for i, c in enumerate(x) if c)
        pivots[j] = [c / x[j] for c in x]


def contrasts(queries, coefficients, cols, scale):
    # Toy version with extra unused coordinates. Take 11 independent
    # residual vectors and a last slot duplicating the first (or zero).
    # Replace the redundant slot by a dummy. Check both choices of basis
    # and all extrema of the closed unit l1 ball.
    k = 12
    M = k * scale
    base = [[int(i == j) for j in range(11)] for i in range(7)]
    base.extend([0] * 7 + list(v) for v in cols)
    variants = {}
    for duplicate in (False, True):
        rows = []
        for j in range(k):
            q = [-1 if j == k - 1 else int(j == i) for i in range(k-1)]
            dummy = j == (0 if duplicate else k-1)
            v = ([0] * 11 if dummy else base[j % 11].copy())
            v += [int(dummy and j == i) for i in range(k)]
            for sign in (1, -1):
                rows.append([1, *q, *(sign * M * x for x in v)])
        independent(rows)
        variants[duplicate] = rows

    count = 0
    for a in queries:
        duplicate = a[0] > 0
        for z in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            beta = coefficients(a, z, 1)
            target = [1] + [0] * (k-1) + beta[:7] + list(outer(a, z)) + [0] * k
            beta.append(0)
            if duplicate:
                beta[-1], beta[0] = beta[0], 0
            weights = [Fraction(scale + sign * b, 2 * M)
                       for b in beta for sign in (1, -1)]
            assert min(weights) > 0
            got = [dot(weights, x) for x in zip(*variants[duplicate])]
            assert got == target
            count += 1
    print("positive full-price lists:", count, "extreme tests, rank", 2*k)


def limits():
    for u in (8, 16, 128, 257):
        k, cap, h = u**4, u**3, u // 2
        assert comb(cap, 3*u) > k**u
        assert u * cap**h * k**h < k**u
        assert u * u**2 == cap
    for u in range(128, 10001):
        r = (u**5 - 1).bit_length()
        assert 2**(r-1) < u**5 <= 2**r and 2*r <= u
        for n in range(5*u, 5*u + 5):
            b = n // (2*r)
            assert 2*b <= u and n - b*r >= 2*u
            assert b * u**2 <= u**3 // 2
    print("counting and incidence: 4 sizes, length and cap:", (10001-128)*5, "lengths")


if __name__ == "__main__":
    limits()
    restriction(*dense_test())
