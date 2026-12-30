"""Full five-sheet surgery presentations, exact rational linking and common frames."""
from fractions import Fraction
from itertools import permutations, product
from math import gcd, lcm

from caps import ID, M, smith


def transpose(a):
    return list(zip(*a, strict=True))


def inverse(a):
    n = len(a)
    b = [list(map(Fraction, row)) + [Fraction(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    for k in range(n):
        i = next(i for i in range(k, n) if b[i][k])
        b[k], b[i] = b[i], b[k]
        b[k] = [x/b[k][k] for x in b[k]]
        for j in range(n):
            if j != k:
                b[j] = [x-b[j][k]*y for x, y in zip(b[j], b[k], strict=True)]
    return [row[n:] for row in b]


def delta(p, i, j):
    return 2*int(i == j) - int(p[i] == j) - int(p[j] == i)


def size(m):
    d = 121
    while d*d < 180000*(m+1):
        d *= 121
    return d, (d-1)//120


def matrix(p, s, t):
    weights = ((s-t, -t), (-t, -s-t))
    coords = list(product(range(2), ID))
    q = [30 if u == 0 else -30 for u, _ in coords]
    a = [[weights[u][v]*delta(p, i, j) for v, j in coords] for u, i in coords]
    c = [[int(i == j)+q[j]*a[i][j] for j in range(10)] for i in range(10)]
    return q, c


def check(m, val, p):
    d, s = size(m)
    t = 1+22*val
    q, c = matrix(p, s, t)
    inv = inverse(c)
    assert smith(list(map(list, transpose(c)))) == (0, [d*d, d*d])
    link = [[-q[i]*inv[i][j] for j in range(10)] for i in range(10)]
    assert all(link[i][j] == link[j][i] for i in range(10) for j in range(10))
    for i in range(10):
        a = i % 5
        order = lcm(*(row[i].denominator for row in inv))
        assert order == (1 if p[a] == a else d*d)
        expected = Fraction((-15 if i < 5 else 15)*d-1800*t, d*d)
        assert expected.denominator == d*d
        assert (link[i][i] - (expected if p[a] != a else 0)).denominator == 1
        if i < 5 and p[a] != a:
            assert link[i][5+i] % 1 == Fraction(1800*t, d*d)
    mean = sum(v[j] % 1 for j, v in enumerate(link[:5])) / 4
    assert Fraction(3, 4) < mean < 1
    assert (d*d*(1-mean) - 15*d - 1800) / 39600 == val
    return mean


def main():
    invs = [p for p in permutations(ID) if all(p[p[i]] == i for i in ID)
            and sum(i == j for i, j in enumerate(p)) == 1]
    assert len(invs) == 15
    cases = 0
    for m in (4, 8, 24, 1200, 4096):
        d, s = size(m)
        assert d == 1+120*s and gcd(120, d) == 1
        for v in ({0, 1, m//2, m} if m > 24 else range(m+1)):
            readings = {check(m, v, p) for p in invs}
            assert len(readings) == 1
            cases += len(invs)
        print("m, common order, guaranteed step", m, d*d, Fraction(39600, d*d))
    # Test every signed contribution, not just the closed form, in small cases.
    for m in (1, 2, 4):
        for states in product(((0, 0), (0, 1), (1, 0), (1, 1)), repeat=m):
            t = 1+22*sum(x*y for x, y in states)
            for i, j in product(ID, repeat=2):
                contribution = lambda z: delta(M if z else ID, i, j)
                actual = -delta(M, i, j) + 11*sum(
                    contribution(x ^ y)-contribution(x)-contribution(y) for x, y in states)
                assert actual == -t*delta(M, i, j)
    other = next(p for p in invs if p != M)
    assert any(delta(M, i, j)-delta(other, i, j) for i, j in product(ID, repeat=2))
    print(cases, "full signed presentations and 276 signed local sums passed")


if __name__ == "__main__":
    assert __debug__
    main()
