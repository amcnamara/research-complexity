"""Author controls for a single branching point and the depth exponents."""
from fractions import Fraction as F
from itertools import product
from math import prod


def check(slots, low_wins):
    # Two ordinary records and two opposite tags.
    z = [F(49, 100), F(51, 100), F(1, 10), F(9, 10)]
    p = [F(47, 100), F(51, 100), F(1, 100), F(1, 100)]
    outcomes = list(product(range(4), repeat=slots-1))

    def avg(f):
        return sum(prod(p[i] for i in a)*f(a) for a in outcomes)

    def many(tags):
        return z[min(tags) if low_wins else max(tags)]

    s = (p[0]+p[1])**(slots-1)
    mu = (z[0]*p[0]+z[1]*p[1])/(p[0]+p[1])
    unique = {}
    for t in (2, 3):
        def extra(a):
            others = [i for i in a if i >= 2]
            return many([t]+others) if others else 0
        unique[t] = (z[t]-avg(extra))/s

    def tagged(a):
        tags = [i for i in a if i >= 2]
        if not tags:
            return 0
        return unique[tags[0]] if len(tags) == 1 else many(tags)

    c = avg(tagged)

    def output(a):
        h = tagged(a) if max(a) >= 2 else (mu-c+sum(z[i]-mu for i in a))/s
        assert 0 <= h <= 1
        return h

    for i in range(4):
        assert avg(lambda a: output((i,)+a)) == z[i]
    return 4**slots


if __name__ == "__main__":
    print(sum(check(n, win) for n in range(2, 7) for win in (True, False)),
          "records, both tag priorities")
    for d in (45010, 50000, 100000):
        assert 2*(30000*d-d//10) < 3*(20000*d-3000)
        assert 1000-d-40-3000+d//10+F(d, 2) < 0
    print("three depth checks passed")
