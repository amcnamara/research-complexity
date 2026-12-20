"""Exact rectangular upper cover and one fixed interior test for the header gap."""
from fractions import Fraction as F
from functools import cache

P = 2048
b, c = F(1, 2), F(1, 100)
m, j, r = 100000, 4096, F(782, 1000)


@cache
def lower(n):
    return F((n**P).bit_length()-1, P)


@cache
def entropy(x):
    # h(x) is within 1/P by integer powers for each log, using opposite signs.
    assert 0 <= x <= 1
    n, d = x.numerator, x.denominator
    if n == 0 or n == d:
        return F(0)
    return lower(d)-x*lower(n)-(1-x)*lower(d-n)


def price(a, g, d):
    # Absolute error <= 3/(2P).
    return (sum((x+y)*entropy((1-d)*y/(x+y))
                for x, y in ((a, g), (1-a, 1-g)) if x+y)-entropy(d))/2


def cover():
    bound = F(778, 1000)
    todo = [(F(0), F(1), F(0), F(1), 0)]
    depth = count = 0
    worst = F(0)
    while todo:
        a, A, g, G, level = todo.pop()
        depth = max(depth, level)
        d = min(F(1), (c+b*a)/G)
        val = price(A, g, d) if A < g else price(b, b, d)
        upper = val + F(3, 2*P)
        if upper < bound:
            count += 1
            worst = max(worst, upper)
            continue
        assert level < 16
        x, y = (a+A)/2, (g+G)/2
        todo.extend((s, S, t, T, level+1) for s, S in ((a, x), (x, A))
                    for t, T in ((g, y), (y, G)))
    reverse = bound+entropy(F(1, 2*j))+F(1, P)
    assert reverse < r
    print("rectangles, depth, worst, reverse upper", count, depth,
          float(worst), float(reverse))


def witness():
    a, g = F(1, 10000), F(1, 4)
    u = (a+g)/2
    d1, d2 = (c+b*a+F(6, m))/g, b+(c+F(6, m))/u
    assert 0 < d1 < d2 < 1
    value = price(a, g, d1)+price(b, b, d2)-price(a, g, d2)
    lower_bound = value-F(9, 2*P)
    assert lower_bound > r
    print("reverse lower", float(lower_bound))
    print("payload sizes and rates", m, j*(1+b)*m, 3+(1+b+c)*m/2, r)


if __name__ == "__main__":
    cover()
    witness()
