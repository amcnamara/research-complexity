"""Small structural checks. No optimization routine or asymptotic inference."""
from fractions import Fraction
from itertools import product, combinations
from math import ceil, log2


def square():
    count = ties = 0
    for n in (1, 2, 3):
        for g in (1, 2):
            b = ceil(log2((n + 1) * (2*g + 1)))
            for s, *a in product(range(2*g + 1), repeat=n+1):
                weights = a + [-2**i for i in range(b)]
                singles = [-2*s*c - c*c for c in weights]
                pairs = [(i, j, -2*u*v)
                         for (i, u), (j, v) in combinations(enumerate(weights), 2)]
                for x in product((0, 1), repeat=n):
                    target = s + sum(v*w for v, w in zip(x, a))
                    assert 0 <= target < 2**b
                    matched = 0
                    for y in range(2**b):
                        xy = list(x) + [(y >> j) & 1 for j in range(b)]
                        score = sum(u*v for u, v in zip(singles, xy))
                        score += sum(v*xy[i]*xy[j] for i, j, v in pairs)
                        assert score == s*s - (target-y)**2 <= s*s
                        count += 1
                        matched += (score == s*s)
                    assert matched == 1
                    ties += matched
    return count, ties


def apex():
    count = 0
    # One retained bit and a one-bit register. Test all small rows,
    # including ones nonzero only on the newly introduced coordinate.
    side = 5
    for c, single, spare, pair in product(range(-3, 4), repeat=4):
        if c == single == 0:
            continue
        zeros = sum(c*s*s - single*(2*s*a+a*a) + spare*(2*s-1) + pair*2*a == 0
                    for a, s in product(range(side), repeat=2))
        # This is a polynomial test of a single spare coefficient.
        # The full register has the additional powers of two in square().
        assert zeros <= 2*side
        count += 1
    return count


def coupled():
    # One active coordinate of the matching segment, read in prices (x,y).
    # Compare all vertex winners against the shared hinge expression.
    count = 0
    faces = 0
    for r in range(1, 5):
        vertices = [(v, tuple((1+v*2**i)*a[i] for i in range(r)))
                    for v in (0, 1) for a in product((0, 1), repeat=r)]
        seen = set()
        for y in product((-1, 0, 1), repeat=r):
            shift = sum(2**i * max(t, 0) for i, t in enumerate(y))
            baseline = sum(max(t, 0) for t in y)
            for delta in (-1, 0, 1):
                x = -shift + Fraction(delta, 10)
                value = baseline + max(0, x+shift)
                winning = set()
                for v, a in vertices:
                    actual = v*x + sum(u*t for u, t in zip(a, y))
                    assert actual <= value
                    assert (actual == value) == (
                        (delta == 0 or v == int(delta > 0)) and
                        all(t == 0 or (u != 0) == (t > 0) for u, t in zip(a, y)))
                    if actual == value:
                        winning.add((v, a))
                if delta == 0 and all(y):
                    assert len(winning) == 2 and winning.isdisjoint(seen)
                    seen.update(winning)
                    faces += 1
                count += 1
        assert seen == set(vertices)
    return count, faces


if __name__ == "__main__":
    assert __debug__
    print("square scores, equalities", square())
    print("visible rows", apex())
    print("coupled winner sets, pairwise disjoint sheets per dimension", coupled())
