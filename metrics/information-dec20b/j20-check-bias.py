"""Exact monotone coupling, averaged translations and a one-bit pivot."""
from fractions import Fraction as F
from itertools import product
from math import prod, comb


def walk(q, cap):
    rho = 1-2*q
    counts = [F(1)]
    mix = [F(0)]*(cap+1)
    for t in range(cap):
        for d, p in enumerate(counts):
            assert p == comb(t, d)*rho**d*(1-rho)**(t-d)
            mix[d] += p
        counts = [(1-rho)*x+rho*y for x, y in zip(counts+[0], [0]+counts)]
        shift = sum(abs(x-y) for x, y in zip(mix, [0]+mix))
        assert shift*rho == 2*(1-(1-rho)**(t+1))
    return cap


def coupling(q):
    total = 0
    for t in range(7):
        bins = [[F(0)]*(t+1) for _ in range(3)]
        for w in product(range(3), repeat=t):
            a, b = t-w.count(0), w.count(2)
            p = prod((q, 1-2*q, q)[i] for i in w)
            for row, k in zip(bins, (a, b, a-b)):
                row[k] += p
            total += 1
        for row, bias in zip(bins, (1-q, q, 1-2*q)):
            assert row == [comb(t, k)*bias**k*(1-bias)**(t-k) for k in range(t+1)]
    return total


def check(p, q, n):
    r = p/(1-p)

    def row(x, y):
        return 1-p if not y else p*(1-q if y == x else q)

    def f(y):
        return (-r)**y.count(0)/(2*max(F(1), r**n))

    letters = (-1, 0, 1)
    count = 0
    for x in product((-1, 1), repeat=n):
        tv = 0
        for y in product(letters, repeat=n-1):
            rest = prod(row(i, j) for i, j in zip(x[1:], y))
            rule = [row(x[0], w)*(1+f((w,)+y)) for w in letters]
            assert sum(rule) == 1 and min(rule) > 0
            tv += rest*sum(abs(a-row(x[0], b)) for a, b in zip(rule, letters))/2
            count += 1
        assert tv == (2*min(p, 1-p))**n/4
    return count


if __name__ == "__main__":
    rates = (F(1, 6), F(1, 5), F(49, 100))
    print("coupled paths", sum(map(coupling, rates)))
    print("averaged steps", sum(walk(q, 60) for q in rates))
    print("pivot rows", sum(check(p, q, 4) for p in (F(1, 3), F(1, 2), F(2, 3)) for q in rates))
