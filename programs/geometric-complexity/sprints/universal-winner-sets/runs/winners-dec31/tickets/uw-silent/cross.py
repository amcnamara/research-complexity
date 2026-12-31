"""Rational adverse checks. Only comparisons of displayed constants and slack products."""
from fractions import Fraction as F
from itertools import combinations, product


def branches():
    # Integer units 1/32 for normalized scores, 1/6 for masses.
    count = 0
    ties = set()
    for j in range(-32, 9):
        z = 4*j
        for l, r in product(range(-1, 2), repeat=2):
            a = l+z
            b = l+2*j+8
            c = l+j+8
            top = max(a, b, c, r)
            if [a, b, c, r].count(top) > 1:
                ties.add(tuple(i for i, x in enumerate([a, b, c, r]) if x == top))
            if j >= 0:
                assert top == max(a, b)
            else:
                assert top >= a+8
            if j <= -24:
                assert top == r and r > max(a, b, c)
            for i, u, v in combinations(range(9), 3):
                m, n, t, s = i, u-1-i, v-1-u, 8-v
                assert m+n+t+s == 6
                local = a*m+b*n+c*t
                if j >= -4:
                    assert local + s <= 6*top-2*s
                if j <= -4:
                    assert local + r*s + 2*(m+n) <= 6*top - 2*(m+n)
                count += 1
    assert ties == {(0, 1), (1, 2), (2, 3)}
    print("branch mixtures, tied pairs:", count, sorted(ties))


def slack():
    # Two old slacks at zero old mass. Test the cap with unequal slacks.
    tol = F(1, 2**16)
    limit = F(7)
    width = 2
    omega = tol / (4*limit*width)
    count = 0
    for i, j in product(range(13), repeat=2):
        sigma = [omega*i/6, omega*(12-i)/6]
        weights = [limit*j/12, limit*(12-j)/12]
        for scale in (F(1, 10**6), F(1), F(10**6)):
            bill = sum(a*b for a, b in zip(sigma, weights))*scale
            assert bill <= tol * scale/4
            for pad in (F(0), F(11, 5)):
                assert (1+pad)*bill <= tol*((1+pad)*scale/4)
                count += 1
    print("relative comparisons:", count)


def anchor():
    # Four-vertex simplex. Every pair is a tested face. Dual at the
    # exposing two-winner price and hidden slacks at the barycenter.
    n = 4
    edges = list(combinations(range(n), 2))
    a = [[int(i not in e) for i in range(n)] for e in edges]
    s = [[F(int(i in e), 2) for i in range(n)] for e in edges]
    for h in range(len(edges)):
        for i in range(n):
            assert any(a[h][i]*r[i] > 0 for r in s) or any(r[i]*s[h][i] > 0 for r in a)
        # One vertex alone misses the other end on both arms of this cross.
        other = edges[h][1]
        assert a[h][other] == 0 and int(edges[h][0] == other) == 0
    print("anchored incidences, single-vertex misses:", n*len(edges), len(edges))


if __name__ == "__main__":
    branches()
    slack()
    anchor()
