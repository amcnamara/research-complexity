"""Independent centered transform and layout counting. Run with Python 3.13."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def mul(p, q):
    result = [0]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                result[i+j] += a*b
    return result


def block(mask, sign):
    # Simultaneously transform the noisy weight and parity.
    out = [0]*7
    for a, b, c, w in [(1, 1, 1, 62), (1, -1, -1, 125),
                       (-1, 1, -1, 8), (-1, -1, 1, 125)]:
        v = [w]
        for i, (x, h) in enumerate(zip((a, a, b, b, c, c), (9, 9, 3, 3, 1, 1))):
            row = [h, sign*x]
            v = mul(v, row[::-1] if mask >> i & 1 else row)
        out = [x+y for x, y in zip(out, v)]
    return out


def spectra():
    assert block(0, 1) == [233280, 0, 262080, 0, 29120, 0, 320]
    invisible = [s for s in range(64) if block(s, 1) == block(s, -1)]
    assert invisible == [0, 15, 48, 63]
    local = [comb(6, i) - sum(s.bit_count() == i for s in invisible) for i in range(7)]
    assert local == [0, 6, 14, 20, 14, 6, 0]
    tests = 0
    for r in (1, 2, 3, 6, 10):
        for n in (20*r, 20*r+1, 56*r, 77*r+1, 130*r):
            pairs = (n-6*r)//2
            counts = [1, 1] if n % 2 else [1]
            for _ in range(r):
                counts = mul(counts, local)
            counts = mul(counts, [comb(pairs, i//2) if i % 2 == 0 else 0
                                  for i in range(2*pairs+1)])
            assert sum(counts) == 2**(pairs+n%2)*60**r
            assert counts == counts[::-1]
            for s, a in enumerate(counts):
                assert a*n**r <= (42*r)**r*comb(n, s)
                tests += 1
    return tests


def truncation(qs):
    # Combine per-site expected signed shift operators at each clean
    # input, before projecting any exponent to the visible count range.
    n = len(qs)
    A = prod(1-2*q for q in qs)
    tests = 0
    for x in product((0, 1), repeat=n):
        out = [[F(0)]*(n+1) for _ in range(n+1)]
        for S in product((0, 1), repeat=n):
            v = [F(1)]
            for bit, q, use in zip(x, qs, S):
                obs = [1-q, q]
                if bit:
                    obs.reverse()
                if use:
                    obs[1] *= -1
                core = [q/2, 0, -q/2] if use else [-q/2, 1-q, -q/2]
                v = mul(v, mul(obs, [a/(1-2*q) for a in core]))
            for k in range(sum(S), n+1):
                for i, val in enumerate(v[n:2*n+1]):
                    out[k][i] += val
        for k, row in enumerate(out):
            error = sum(abs(a-(i == sum(x))) for i, a in enumerate(row))
            assert error <= 1/(2**k*A*A)
            if k == n:
                assert error == 0
            tests += 1
    return tests


if __name__ == "__main__":
    print("layout and size checks", spectra())
    print("conditional truncation checks", sum(truncation(q) for q in (
        [F(0), F(1, 10), F(2, 5), F(0)],
        [F(i, 100) for i in (1, 2, 4, 5, 6)],
        [F(i, 100) for i in (49, 0, 12, 34, 17)])))
