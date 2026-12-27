"""Exact controls for lower.md. Run with Python 3.11+."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, isqrt


def test_tables():
    # Four light orbits plus an orbit queried on every traversal. Repeated slots.
    fixed = (2, 3, 4, 5)
    rows = [(0,), (1,), (2, 2), (3,), (0, 1), (3, 2), (2, 1), (3, 0)]
    q = 3
    n = len(rows)
    hits = [sum(i in r for r in rows) for i in range(len(fixed))]
    assert max(hits) == 3
    overlap = Q(sum(bool(set(a) & set(b)) for a in rows for b in rows), n*n)
    assert overlap <= sum(Q(h, n)**2 for h in hits) <= q*Q(max(hits), n)

    def output(r, bits, heavy):
        # Each switch gives 1 for constant, 0 for balanced. Flip all signs together.
        return (-1)**(heavy + sum((1-bits[i]) for i in r))

    co = [Q(0)]*(q+1)
    for r in rows:
        seen = sorted(set(r))
        for bits in product((0, 1), repeat=q):
            s = sum(bits)
            co[s] += Q(output(r, dict(zip(seen, bits)), 0), n*comb(q, s))
    assert all(abs(c) <= 1 for c in co)

    for j in range(17):
        x = Q(j, 16)
        mean = ms = S = Q(0)
        for bits in product((0, 1), repeat=len(fixed)):
            weight = x**sum(bits) * (1-x)**bits.count(0)
            p = Q(sum(output(r, bits, 0) for r in rows), n)
            assert p == -Q(sum(output(r, bits, 1) for r in rows), n)
            mean += weight*p
            ms += weight*p*p
            S += weight * (6+sum(a if b else Q(a % 2, a)
                                 for a, b in zip(fixed, bits)))/(6+sum(fixed))
        b = (6+sum(Q(a % 2, a) for a in fixed))/(6+sum(fixed))
        assert S == x+(1-x)*b
        assert 0 <= ms-mean**2 <= overlap
        assert mean == sum(c*comb(q, s)*x**s*(1-x)**(q-s) for s, c in enumerate(co))
        if x == 1:
            # Randomizing the common orbit would give maximal variance.
            assert ms == mean**2 == 1 and overlap < 1
    return overlap


def gaps():
    for u in range(2, 65):
        t, N = factorial(u), 1 << (u*u)
        S = Q(N-t, N)
        assert isqrt(S.numerator)**2 != S.numerator or isqrt(S.denominator)**2 != S.denominator
        assert t*(1 << (u*u//2)) < N
        sparse = Q(2*(t-1), N*t)
        balanced = Q(t, 2*N)
        assert 0 < sparse <= balanced < Q(1, 2)
        for d in (sparse, balanced):
            assert 2*d*(1-d)/d == 2*(1-d)
            assert 2*(d/2)*(1-d/2)/d == 1-d/2


if __name__ == "__main__":
    gaps()
    print(f"16 light templates, 17 mixture parameters, ordered overlap {test_tables()},"
          " exact gaps at u=2..64")
