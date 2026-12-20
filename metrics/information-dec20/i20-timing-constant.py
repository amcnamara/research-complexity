"""Exact comparisons and small-word controls for the one-bit separation."""
from fractions import Fraction as Q
from functools import cache

B = 65536
M = B**3
C = Q(1, 2)
CUT = Q(7, 9)
LOW = (1, Q(7, 8), Q(3, 4), Q(9, 14))
HIGH = (1, Q(9, 14), Q(3, 5), Q(11, 20), C)


def ln_unit(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    k = 16
    lo = 2*sum(z**j/j for j in range(1, 2*k, 2))
    return lo, lo+2*z**(2*k+1)/((2*k+1)*(1-z*z))


@cache
def log2(x):
    assert x > 0
    x = Q(x)
    i = x.numerator.bit_length()-x.denominator.bit_length()
    if x < Q(2)**i:
        i -= 1
    lo, hi = ln_unit(x/Q(2)**i)
    l2, h2 = ln_unit(Q(2))
    return i+lo/h2, i+hi/l2


def combine(parts):
    low = high = Q(0)
    for weight, (x, y) in parts:
        assert x <= y
        low += weight*(x if weight >= 0 else y)
        high += weight*(y if weight >= 0 else x)
    # Round endpoints outwards to keep later sums small.
    k = 10**16
    return Q(low*k//1, k), -Q((-high)*k//1, k)


def entropy(x):
    return combine([(-v, log2(v)) for v in (x, 1-x) if v])


def price(a, g, d):
    assert 0 <= a <= 1 and 0 <= g <= 1 and C <= d <= 1
    terms = [(-C, entropy(d))]
    for x, y in ((a, g), (1-a, 1-g)):
        if x+y:
            terms.append((C*(x+y), entropy((x+d*y)/(x+y))))
    return combine(terms)


def upper(grid, floor):
    terms = [(1, entropy(C/B)), ((1-C)/2, log2(1+1/(B*C)))]
    for v, w in zip(grid, grid[1:]):
        g = max(C/v, floor)
        terms.extend([(1, price(0, g, w)), (-1, price(0, g, v))])
    return combine(terms)


def lower():
    terms = []
    v = Q(1)
    for j in range(1, 9):
        d = 1-Q(j, 16)
        g = C/d
        a = g/B**2
        w = min(1, d+Q(1, B)+6/(M*g))
        assert M*(a+(1-a)*(1+B)+g*w) <= 6+M*(1+B+C)
        terms.extend([(1, price(a, g, w)), (-1, price(a, g, v))])
        v = w
    return combine(terms)


def controls():
    count = 0
    for n in list(range(2, 40))+[B, B+1, B+3]:
        l = n//2
        def counts(t):
            if t < 40:
                return range(t+1)
            return sorted({0, 1, t, *(t*j//72 for j in range(73))})
        for i in counts(l):
            for j in counts(n-l):
                a, g, freq = Q(i, l), Q(j, n-l), Q(2*(i+j), n)
                grid = LOW if freq <= CUT else HIGH
                assert g*grid[-1] <= C+B*a
                for v in grid[:-1]:
                    if C+B*a < g*v:
                        assert g > C/v and a <= Q(1, B)
                        if n >= B and grid == HIGH:
                            assert g >= CUT-Q(2, B)
                count += 1
    return count


if __name__ == '__main__':
    for name, bounds in [('low', upper(LOW, 0)), ('high', upper(HIGH, CUT-Q(2, B))),
                         ('no header', lower())]:
        lo, hi = bounds
        if name == 'no header':
            assert lo > Q(152, 1000)
        else:
            assert hi < Q(148, 1000)
        cut = {"low": 147046, "high": 146844, "no header": 152864}[name]
        assert Q(cut, 10**6) < lo <= hi < Q(cut+1, 10**6)
        print(name, lo, hi, "approx", float(lo))
    print(controls(), "frequency controls")
