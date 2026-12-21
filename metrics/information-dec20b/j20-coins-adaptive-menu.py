"""Rational controls for the adaptive menu lower bound. Run with python3.13 -B."""
from fractions import Fraction as F
from math import comb, factorial


def rank(rows):
    a = [list(map(F, row)) for row in rows]
    r = 0
    for j in range(len(a[0])):
        i = next((i for i in range(r, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[r], a[i] = a[i], a[r]
        for i in range(r+1, len(a)):
            scale = a[i][j]/a[r][j]
            a[i] = [x-scale*y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def half_integral(k, m, i):
    # On [0,1], eta(r) = r^(k+1) (1-r^(m+2))^(m+1).
    # The needed jet at zero and the boundary vanishing through order m agree.
    total = F(0)
    for j in range(m+2):
        degree = k+1+(m+2)*j
        if degree >= i:
            total += (-1)**j * comb(m+1, j) * F(
                factorial(degree), factorial(degree-i)*(degree-i+3))
    return total


def ranks(k):
    m = 2*k+4
    ix = range(2, k+3)
    limits = {i: half_integral(k, m, i) for i in range(4, m+1)}
    for i, value in limits.items():
        assert value == (-2*factorial(k+1) if i == k+4 else 0)
    # The common strictly positive s factor on the anti-diagonal is omitted.
    assert rank([[limits[r+j] for j in ix] for r in ix]) == k+1
    for directions in (
        [(1, F(1) + j*F(1, 10**10)) for j in range(k)],
        [(0, 1), (1, 0), (0, 0), (2, -3)] * (k//4) +
        [(1, -1)] * (k % 4),
    ):
        assert len(directions) == k
        vectors = [[u**(m-i) * v**i for i in range(m+1)] for u, v in directions]
        mixed = [sum((-1)**j * (j+1)*x for j, x in enumerate(xs)) for xs in zip(*vectors)]
        assert rank([[mixed[r+j] for j in ix] for r in ix]) <= k
    return len(limits)


def count(ps):
    law = [F(1)]
    for p in ps:
        law = [(1-p)*x + p*y for x, y in zip(law+[0], [0]+law)]
    return law


def postprocess(q, lo, hi):
    n = len(q)
    answers = [F(0)]*(n+1)
    for r, mass in enumerate(count(q)):
        for i, x in enumerate(count([hi]*r + [lo]*(n-r))):
            answers[i] += mass*x
    assert answers == count([lo+(hi-lo)*p for p in q])


if __name__ == "__main__":
    integrals = sum(ranks(k) for k in range(1, 9))
    cases = 0
    for n in range(1, 10):
        qs = [F(i+1, n+1) for i in range(n)]
        for lower, upper in [(0, 1), (1, 1), (0, F(1, 10**12)),
                             (F(1, 3), F(1, 3)+F(1, 10**12)), (F(2, 3), 1)]:
            postprocess(qs, lower, upper)
            cases += 1
    print(f"{integrals} integrals, 8 full and 16 deficient rank checks, {cases} count kernels")
