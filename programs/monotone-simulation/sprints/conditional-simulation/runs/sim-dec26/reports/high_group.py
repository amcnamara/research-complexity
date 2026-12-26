"""Finite checks of the positive projection, including concentrated negatives."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


def completion():
    checks = Counter()
    for r in (3, 6, 8):
        for g, h in product((1, 2), (0, 1, 2)):
            m = 2*g + h
            d = m + 1  # smallest group half-size that can hold these marks
            for c in range(r):
                for size in range(h+1):
                    for pins in combinations([j for j in range(r) if j != c], size):
                        mask = sum(1 << j for j in pins)
                        for y in range(1 << r):
                            if not y & (1 << c):
                                checks["guard"] += 1
                                continue
                            image = y & ~mask
                            assert image & (1 << c) and image | y == y
                            t = y.bit_count()
                            for a in range(max(1, t-g), min(r-size, t+g)+1):
                                need = a+g-image.bit_count()
                                assert 0 <= need <= m
                                assert d+1+need <= 2*d
                                assert r*d+image.bit_count()+r-a+need == r*d+r+g
                                checks["exact upper"] += 1
                                if need == m:
                                    checks["all marks needed"] += 1
    assert checks["all marks needed"]
    return dict(checks)


def survival():
    checks = Counter()
    for d in range(3, 7):
        # Every zero group has d candidate live positions, and the selected
        # high group has d-1 possible positions for each added edge.
        zeros = set(range(d))
        for m in range(1, d):
            for z in range(d):
                marks = list(combinations(range(d-1), m))
                good = sum(set(R).isdisjoint(range(z)) for R in marks)
                assert good == comb(d-1-z, m)
                for u, v in product(range(d+1), repeat=2):
                    requests = [set(range(u)), set(range(v))]
                    J = {i for i in range(2) if 2*len(requests[i]) > d}
                    live = [zeros if i not in J else {None} for i in range(2)]
                    kept = sum(i not in requests[0] and j not in requests[1]
                               for i, j in product(*live))
                    rate = Fraction(kept*good, len(live[0])*len(live[1])*len(marks))
                    expected = Fraction(comb(d-1-z, m), comb(d-1, m))
                    for i in {0, 1}-J:
                        expected *= Fraction(d-len(requests[i]), d)
                    assert rate == expected
                    if 2*m*z <= d-1:
                        assert rate >= Fraction(1, 8)
                        if u == d or v == d:
                            checks["full zero group rescued"] += 1
                    if z == d-1:
                        assert rate == 0
                        checks["high group blocked"] += 1
                    checks["conditional rates"] += 1
    return dict(checks)


if __name__ == "__main__":
    print(completion())
    print(survival())
