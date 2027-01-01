"""Exact checks of adjacent ratios, zero tails, ties and reflected chains."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product

BETA = F(17, 16)
DELTA = F(1, 4)
ETA = F(1, 4)
B = 3
D = 35
KNOTS = [(1/BETA**i, BETA**i) for i in range(D+1)]


def reflection(length):
    if length == 1:
        return 0
    half = (length+1)//2
    c = BETA**(length-1)
    reflected = set()
    for u, v in KNOTS[:half]:
        assert c*u >= v
        image = (v/c, c*u)
        assert c*(image[0]-u) == -(image[1]-v)
        reflected.add(image)
    assert set(KNOTS[:half]) | reflected == set(KNOTS[:length])
    return reflection(half)+1


def winners(a, b):
    costs = [a*x+b*y for x, y in KNOTS]
    best = min(costs)
    return [i for i, v in enumerate(costs) if v == best]


def examples():
    # Adjacent slopes attain interiors, both ends of shared tie
    # intervals, the last unbounded interval and exact zero tails.
    ratios = {F(1), F(0)} | {BETA**(-i) for i in (1, 2, 3, 4, 5, 68, 69, 70, 110)}
    cases = {}
    for a, b in product(sorted(ratios), repeat=2):
        row = (F(1), a, a*b)
        for ts in product(winners(*row[:2]), winners(*row[1:])):
            cases.setdefault(ts, set()).add(row)
    return cases


def key(ts, word):
    weights = [F(1)]
    block = [0]
    for t in ts:
        if t == D:
            weights.append(F(1))
            block.append(block[-1]+1)
        else:
            weights.append(weights[-1]*BETA**(-2*t))
            block.append(block[-1])
    first = min((block[i] for i in range(B) if word[i]), default=B)
    score = sum(weights[i]*word[i] for i in range(B) if block[i] == first)
    return -first, score


def order():
    assert BETA**B < 1+DELTA
    assert BETA**(2*D-1) > B/(ETA*DELTA)
    cases = examples()
    n = shared = 0
    for ts, rows in cases.items():
        words = sorted(product((F(0), ETA, F(1)), repeat=B), key=lambda x: key(ts, x))
        for row in rows:
            values = [sum(a*b for a, b in zip(row, x, strict=True)) for x in words]
            for i, j in combinations_with_replacement(range(len(values)), 2):
                assert values[i] <= (1+DELTA)**3*values[j]
                n += 1
        if len(rows) > 1:
            shared += 1
    return len(cases), shared, n


def crossing():
    n = 0
    for m in range(2, 10):
        for a, b in combinations_with_replacement(range(1, 2**m), 2):
            same, left, right = a & b, a & ~b, b & ~a
            if same and left and right:
                anchor, x, y = same & -same, left & -left, right & -right
                assert a & anchor == b & anchor == anchor
                assert (a & x, b & x) == (x, 0)
                assert (a & y, b & y) == (0, y)
                n += 1
    return n


if __name__ == "__main__":
    for i in range(1, D+2):
        assert reflection(i) == (i-1).bit_length()
    print("reflected chains 1 through", D+1)
    print("knot lists, shared lists, ordered pairs", *order())
    print("crossing tests", crossing())
