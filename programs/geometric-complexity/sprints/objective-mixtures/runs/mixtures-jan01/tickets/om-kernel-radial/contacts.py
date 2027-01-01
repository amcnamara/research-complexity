"""Exact symmetry checks for the direct common-winner mixture only."""
from fractions import Fraction as F
from math import comb


def loss(mode, j):
    return (mode + j) * (mode + j - 1) // 2


def moments(r, size, h):
    n = 3*r - size
    return (F(comb(h, 2), comb(size, 2)),
            F(h*(r-h), size*n),
            F(comb(r-h, 2), comb(n, 2)))


def layer(r, size, h):
    n = 3*r - size
    return (F(h, size), F(r-h, n), *moments(r, size, h))


def check(r, m, base):
    k = 3*r
    d = comb(k, 2)
    p, q, ii, io, oo = [F(x+y, 2) for x, y in
                       zip(layer(r, m, base), layer(r, m, base+1))]
    assert (m-1)*ii + (k-m)*io == p*(r-1)
    assert m*io + (k-m-1)*oo == q*(r-1)
    assert abs(p-q) >= F(1, 5*r)
    wrong = total = tight = 0
    for a in range(m+1):
        for b in range(k-m+1):
            for mode in (-1, 0, 1):
                total += 1
                avg = (loss(mode, 0) + mode*(a*p+b*q) +
                       comb(a, 2)*ii + a*b*io + comb(b, 2)*oo)
                zero = (mode == 0 and a+b <= 1) or (mode == 1 and a+b == 0)
                contact = ((base == 0 and mode == 0 and a == 2 and b == 0)
                           or (base == 1 and mode == -1 and
                               ((a == m and b == 0) or
                                (r == 3 and a == 0 and b == k-m))))
                assert (avg == 0) == (zero or contact), (r, m, a, b, mode, avg)
                if contact:
                    tight += 1
                if avg:
                    assert avg >= F(1, 2*d)
                    wrong += 1
    return total, tight, wrong


def verify():
    totals = [0, 0, 0]
    identities = 0
    for r in range(3, 17):
        for m, base in [(2, 0)] + [(m, 1) for m in range(2, 2*r+1)]:
            obs = check(r, m, base)
            totals = [x+y for x, y in zip(totals, obs)]
        for m in range(2*r+1, 3*r+1):
            z = m - 2*r - 1
            for j in range(m-2*r, r+1):
                q = 3*r-m-(r-j)
                assert loss(-1, j) == comb(z, 2)+z*q+comb(q, 2)
                identities += 1
    print("orbit cases, contacts, positive", *totals)
    print("absent-label equations", identities)


if __name__ == "__main__":
    verify()
