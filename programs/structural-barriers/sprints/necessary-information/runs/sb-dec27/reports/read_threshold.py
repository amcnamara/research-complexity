"""Finite controls for read_threshold.md. Run with Python 3."""

from fractions import Fraction as F
from itertools import combinations, product


def lottery(r):
    t = F(r-2, 3*(r-1))
    x = 1/(3*(1-t))
    z = x/(4*(1-x))
    e = F(1, 4*r)
    g = (t/r)**r / (16*r)
    a, b = t+g, t-z*g
    y = x+x*g/(2*(1-t))
    L = 1/(1+t)+z*g/4
    assert 0 < b < t < a < 1 and 0 < x < y < 1
    assert 1-(1-a)*y > F(2, 3)
    assert 1-(1-y)*(1-b)*F(r-1, r) > F(2, 3)
    assert (1+a)*L - (t/r)**r*e < 1 and (1+b)*L < 1
    assert (1-e)**r >= F(3, 4)
    # 2^(-L) < 2^(-3/4) < 3/4, by taking fourth powers.
    assert L > F(3, 4) and F(1, 8) < F(3, 4)**4


def charges(r):
    for j, v, miss in product(range(r+1), range(2), range(2)):
        if v and j == r and not miss:
            w = 2
        elif v and 2 <= j < r:
            w = 2-F(1, j)
        else:
            w = int(j+v > 0)
        assert j+(r-1)*v <= 1+(r-1)*(w+miss)
        yield 1


def signed_sample():
    # Four overlapping windows. The posterior is not a product measure.
    words = list(product(range(2), repeat=5))
    windows = [{j, j+1} for j in range(4)]
    mass = {x: 1 + 3*int(x[0] == x[2] == x[4]) + x[1]*x[3] for x in words}
    sets = [set(t) for size in range(5) for t in combinations(range(4), size)]

    def observed(s, x):
        return tuple((x[j], x[j+1]) for j in sorted(s))

    def f(s, x):
        return sum(x[i] for i in set().union(*(windows[j] for j in s))) % 2

    p = F(1, 3)
    # Group by previously revealed contents. Compare the covariance
    # sum with the improvement seen in the next independent sample.
    count = 0
    for known in [{0}, {1, 3}, set()]:
        for obs in set(observed(known, x) for x in words):
            cell = [x for x in words if observed(known, x) == obs]
            total = sum(mass[x] for x in cell)
            g = {x: (x[0]^x[2]) | (x[3]*x[4]) for x in cell}
            mean = F(sum(mass[x]*g[x] for x in cell), total)
            cov = [sum(mass[x]*(g[x]-mean)*f(s, x) for x in cell)/total for s in sets]
            signs = [(c > 0) - (c < 0) for c in cov]
            estimate = 0
            for sample in sets:
                prob = p**len(sample) * (1-p)**(4-len(sample))
                groups = {}
                for x in cell:
                    groups.setdefault(observed(sample, x), []).append(x)
                for group in groups.values():
                    change = sum(mass[x]*(g[x]-mean) for x in group)
                    W = sum(sign*f(s, group[0])/p**len(s)
                            for sign, s in zip(signs, sets) if s <= sample)
                    estimate += prob * change * W / total
            assert estimate == sum(map(abs, cov))
            count += 1
    return count


def slopes(D):
    # Exhaust all slope subsets, stars, and base lines. Each other
    # direction must occur exactly once at every offset along the line.
    count = 0
    for r in range(3, D+1):
        for family in combinations(range(D), r):
            for j, a in product(family, range(D)):
                for k in family:
                    if j != k:
                        assert len({(a+(j-k)*x) % D for x in range(D)}) == D
                        count += 1
    return count


if __name__ == "__main__":
    for r in range(3, 129):
        lottery(r)
    print("126 lotteries, point charges:", sum(sum(charges(r)) for r in range(3, 129)))
    print("Signed conditional identities:", signed_sample())
    print("Offset tests:", sum(map(slopes, [3, 5, 7, 11])))
