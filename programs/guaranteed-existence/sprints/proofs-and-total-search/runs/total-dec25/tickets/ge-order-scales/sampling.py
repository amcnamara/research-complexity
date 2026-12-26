"""Exact controls for the reference kernel. No evaluation of deleted sources."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, prod


def B(h):
    return Q(1, h+1) - Q(1, 2**h)


@cache
def kernel(k, D):
    # Scale each binomial coefficient times B_h to an integer.
    scale = (D+1)*2**D
    a = [comb(D+1, h+1)*2**D - comb(D, h)*(D+1)*2**(D-h)
         for h in range(D+1)]
    assert all(Q(a[h], scale) == comb(D, h)*B(h) for h in range(D+1))
    p = [1]
    for _ in range(k):
        out = [0]*(len(p)+D)
        for j, c in enumerate(p):
            for h, v in enumerate(a):
                out[j+h] += c*v
        p = out
    return tuple(p), scale**k


def counts(n, m, k, D):
    N, M = n-k-3, m-k-3
    p, factor = kernel(k, D)
    assert k*D <= N
    bottom = comb(N, M)*factor
    return [Q(c*comb(N-k*D, M-h), bottom) if h <= M else Q(0)
            for h, c in enumerate(p)]


def value(n, m, k, D):
    N, M = n-k-3, m-k-3
    p, factor = kernel(k, D)
    other = N-k*D
    assert 0 <= M <= other
    term = comb(other, M)
    total = 0
    for h in range(min(M, k*D)+1):
        total += term*p[h]
        term = term*(M-h)//(other-M+h+1)
    return Q(total, comb(N, M)*factor)


def exhaustive(n, m, k, D):
    N, M = n-k-3, m-k-3
    value = Q(0)
    for h in product(range(D+1), repeat=k):
        if sum(h) <= M:
            value += prod(comb(D, i)*B(i) for i in h)*comb(N-k*D, M-sum(h))
    return value / comb(N, M)


def check_ratio(n, m, k, D):
    N, M, d = n-k-3, m-k-3, k*D
    assert M < N-d
    a = counts(n, m, k, D)
    b = counts(n, m+1, k, D)
    delta = Q(0)
    for h in range(min(M, d)+1):
        ratio = Q(M+1, M+1-h)*Q(N-M-d+h, N-M)
        assert b[h] == ratio*a[h]
        delta += (ratio-1)*a[h]
    new = b[M+1] if d > M else 0
    assert delta+new == sum(b)-sum(a)
    return sum(a), sum(b), new


def adjacent():
    # Compare two columns on three consecutive sizes. The combination
    # with zero at the midpoint is formed exactly, before any rounding.
    n, k = 4096, 3
    for m in (128, 256, 512):
        D1, D2 = 3*n//m, 8*n//m
        left, right = [], []
        for D, row in [(D1, left), (D2, right)]:
            row.extend(value(n, m+j, k, D) for j in range(3))
        assert left[0] < left[1] and right[0] > right[1]
        f = [x/(left[0]+left[1])-y/(right[0]+right[1])
             for x, y in zip(left, right)]
        assert f[0] == -f[1] < 0
        print(f"m={m} margin={float(f[1]):.8f} scaled={float(m*f[1]):.6f}"
              f" second difference={float(f[2]-2*f[1]+f[0]):.8f}")


def dyadic():
    n, k = 4096, 3
    sizes = (128, 256, 512)
    rows = []
    for r in sizes:
        row = [value(n, m, k, 5*n//r) for m in sizes]
        rows.append(row)
        print(f"target={r} relative values", *(f"{float(v/row[sizes.index(r)]):.5f}"
                                                for v in row))
    for j in range(len(sizes)):
        assert rows[j][j] == max(row[j] for row in rows)


if __name__ == "__main__":
    cases = new_sizes = 0
    for k, D in product((2, 3), (3, 5, 7)):
        for M in range(k*D+2):
            args = (64, M+k+3, k, D)
            a, b, new = check_ratio(*args)
            assert a == exhaustive(*args) == value(*args)
            cases += 1
            new_sizes += bool(new)
    print(f"exact projection and ratio cases={cases}, new support nonzero={new_sizes}")
    assert new_sizes > 0
    dyadic()
    adjacent()
