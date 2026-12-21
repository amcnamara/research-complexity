"""Exact binomial-score and telescope checks, plus numerical physical controls."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import comb, factorial
from itertools import combinations

getcontext().prec = 70
getcontext().Emin = -999999999


def times(p, f):
    # Multiply a list of masses by 1+p(z-1).
    return [x+p*(y-x) for x, y in zip(f+[0], [0]+f)]


def diff(f):
    return [y-x for x, y in zip(f+[0], [0]+f)]


def score():
    count = 0
    for m in range(1, 17):
        for b in (F(1, 7), F(1, 2), F(23, 157)):
            law = [F(1)]
            for _ in range(m):
                law = times(b, law)
            for d in range(1, m+1):
                derivative = [F(1)]
                for _ in range(m-d):
                    derivative = times(b, derivative)
                for _ in range(d):
                    derivative = diff(derivative)
                assert sum(x*x/y for x, y in zip(derivative, law)) == 1/(comb(m, d)*(b*(1-b))**d)
                count += 1
    return count


def replacement():
    count = 0
    for t in range(1, 13):
        b = F(t, 40)
        sites = [F(t+i, 50) for i in range(6)] + [b]*8

        def deleted(a):
            f = [F(1)]
            for i, p in enumerate(sites):
                f = diff(f) if i in a else times(p, f)
            return f
        for d in range(1, 5):
            for a in combinations(range(6), d):
                rem = set(a)
                out = deleted(a)
                for j, i in enumerate(a):
                    h = rem | {6+j}
                    rem = h-{i}
                    assert out == [p+(b-sites[i])*q for p, q in zip(deleted(rem), deleted(h))]
                    out = deleted(rem)
                    count += 1
    return count


def ideal(x, g, n):
    r = x/n
    y = r*(g-r)
    return sum((-1)**(j+1)*y**j/(2*factorial(2*j)) for j in range(1, 24))


def probability(x, g, t, n):
    r = x/n
    return (1-((g-r)*(-r*t).exp()-r*(-(g-r)*t).exp())/(g-2*r))/2


def pairs(n):
    m = n//400
    a = D(m)/n
    for x, c in [(4, 64), (16, -20), (64, 1)]:
        g = 2 if c > 0 else 1
        yield m*abs(c), D(x), g, D(x), 3-g
    for l, u, h in [(4, 16, -128*a), (16, 64, 32*a)]:
        for j in range(m):
            dx = D(u-l)/m
            x = l+(j+D('.5'))*dx
            yield 1, x+h*dx, 1, x, 1


def checks():
    cases = 0
    for n in [4000, 8007, 16003, 64011]:
        pp = list(pairs(n))
        masses = [sum(m*ideal(x, g, n) for m, x, g, y, h in pp),
                  sum(m*ideal(y, h, n) for m, x, g, y, h in pp)]
        gap = abs(masses[0]-masses[1])
        assert max(masses) < D('.7') and gap*n*n < 300
        for t in [1, 2, 5, 20, n//100, n//5, n]:
            data = [(m, probability(x, g, t, n), probability(y, h, t, n))
                    for m, x, g, y, h in pp]
            mean = sum(m*(p-q) for m, p, q in data)
            second = sum(m*(p*p-q*q) for m, p, q in data)
            assert abs(mean)*n**2 < 1000*t
            assert abs(second)*n**2 < 1000*t**2
            assert max(abs(p-q) for m, p, q in data)*n < 1000
            cases += 1
    return cases


if __name__ == "__main__":
    print("exact weighted score norms", score())
    print("exact deleted-factor replacements", replacement())
    print("numerical main and bridge pairs", checks())
