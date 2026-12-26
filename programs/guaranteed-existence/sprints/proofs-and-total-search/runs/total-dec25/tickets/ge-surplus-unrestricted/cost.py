"""Actual merged rational terms, Newton coefficients and denominator checks."""

from collections import Counter
from fractions import Fraction as Q
from math import comb, lcm


def coeff(n, k):
    return Q((-1)**k, n*comb(n+k, k))


def newton(n):
    den = lcm(*range(n, 2*n+1))
    for k in range(n+1):
        a = coeff(n, k)
        assert den % a.denominator == 0
        assert a == sum(Q((-1)**(k-i)*comb(k, i), n+i) for i in range(k+1))
        assert sum(comb(k, i)*coeff(n, i) for i in range(k+1)) == Q(1, n+k)
    assert den < (1 << (8*n))
    return den


def excess(line):
    for i, x in enumerate(line):
        for y in line[i+1:]:
            yield x | y, sum(line[:i])


def exact(n):
    m = 2*n
    rows = [[1 << (i*n+j) for j in range(n)] for i in range(m)]
    holes = list(zip(*rows))
    sources = [(0, sum(line), 1) for line in rows]
    sources += [(p, z, 1) for line in holes for p, z in excess(line)]
    sources += [(p, z, -1) for line in rows for p, z in excess(line)]
    merged = Counter()
    nonzero = 0
    full = (1 << (m*n))-1
    for subset in range(1 << n):
        scale = coeff(n, subset.bit_count())
        neg = sum(sum(h) for j, h in enumerate(holes) if subset >> j & 1)
        for p, z, sign in sources:
            if p & neg:
                continue
            key = (p, z | neg)
            assert key not in merged or key == (0, full)
            merged[key] += sign*scale
            nonzero += 1
    target = m*2**n + n*comb(m, 2)*2**(n-1)
    if n >= 2:
        target += m*comb(n, 2)*2**(n-2)
    assert target == nonzero == len(merged)+m-1
    assert all(merged.values()) and merged[0, full] == m*coeff(n, n)
    assert max(map(abs, merged.values())) == Q(1, n)
    den = lcm(*(v.denominator for v in merged.values()))
    assert newton(n) % den == 0
    assert den == lcm(*range(1, 2*n))
    assert max(v.denominator for v in merged.values()) == n*comb(2*n-1, n-1)

    def price(j):
        return sum(comb(n-j, k)*abs(coeff(n, k)) for k in range(n-j+1))

    cost = sum(map(abs, merged.values()))
    assert cost == m*price(0)+n*comb(m, 2)*price(1)+m*comb(n, 2)*price(2)
    if n <= 3:
        boards = [0]*(full+1)
        for (p, z), c in merged.items():
            free = full ^ (p | z)
            u = free
            w = int(c*den)
            while True:
                boards[p | u] += w
                if not u:
                    break
                u = (u-1) & free
        assert min(boards) == max(boards) == den
    print(f"n={n} support={len(merged)} price={cost} denominator={den}")


if __name__ == "__main__":
    for n in range(1, 8):
        exact(n)
    for n in (8, 16, 32, 64, 128):
        print(f"n={n} common denominator bits={newton(n).bit_length()}")
