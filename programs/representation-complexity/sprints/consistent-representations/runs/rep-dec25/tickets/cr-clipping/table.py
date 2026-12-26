"""A true quadratic violating the cut rule and a separate abstract test table."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, prod

EVERY = list(product((-1, 1), repeat=3))
EVEN = [x for x in EVERY if prod(x) == 1]
NEG = [tuple(-a for a in x) for x in EVEN]
WORDS = [x+y for x, y in product(EVERY, repeat=2)]
CELL = {x+y for x, y in product(EVEN, repeat=2)}


def score(z):
    x, y = z[:3], z[3:]
    if x == y == NEG[0]:
        return 2
    if z in CELL and x != y and (x, y) != (EVEN[0], EVEN[1]):
        return 1
    return 0


def sign_sum(function):
    return sum((1 if z in CELL else -1) * function(z) for z in WORDS)


def restrictions():
    cases = 0
    for d in range(1, 7):
        B = comb(d, d//2)
        for fixed in combinations(range(6), 6-d):
            for target in product((-1, 1), repeat=6-d):
                face = [z for z in WORDS if tuple(z[i] for i in fixed) == target]
                assert len(face) == 2**d
                for cutoff in (-1, 0, 1, 2):
                    # Parity of all six differs by a constant sign on this face.
                    assert abs(sum(prod(z) for z in face if score(z) > cutoff)) <= B
                    cases += 1
    return cases


def cost(z):
    # exp((2*score - 1)*log 64) with unit cap
    return Fraction(64)**(2*score(z)-1)


def full():
    counts = []
    for a, b in product((1, -1), repeat=2):
        inside = [z for z in WORDS if prod(z[:3]) == a and prod(z[3:]) == b]
        outside = set(WORDS) - set(inside)
        counts.append([sum(score(z) == j for z in inside) for j in range(3)])
        # For this fixed scale the cap expression is linear between atom sizes.
        for t in {cost(z) for z in WORDS}:
            assert sum(min(t, cost(z)) for z in inside) - sum(
                cost(z) for z in outside) <= 9*t
    assert counts == [[5, 11, 0], [16, 0, 0], [16, 0, 0], [15, 0, 1]]
    return counts


def transversal():
    for perm in permutations(range(4)):
        if (all(score(x+EVEN[perm[i]]) == 1 for i, x in enumerate(EVEN))
                and all(score(x+NEG[perm[i]]) == 0 for i, x in enumerate(NEG))):
            return perm
    raise AssertionError("missing identifying restriction")


def pairing_cut():
    for d in (4, 6, 8):
        def effective(x):
            return tuple(x[0]*v for v in x[1:d]) + x[d:]

        excess = 0
        for x in product((-1, 1), repeat=2*d):
            z = effective(x)
            assert prod(z) == prod(x)
            assert z == effective(tuple(-v for v in x[:d]) + x[d:])
            assert sum(z) != 0
            if sum(z) > 0:
                excess -= prod(x)
        local = comb(d, d//2)**2
        assert excess == 2*comb(2*d-2, d-1)
        assert local < excess < comb(2*d, d)
        print("half length, local budget, actual, unsplit budget",
              d, local, excess, comb(2*d, d))


if __name__ == "__main__":
    pairing_cut()
    print("single parity checks", restrictions())
    print("histograms", full())
    strict = sign_sum(lambda z: int(score(z) > 0))
    double = sign_sum(lambda z: min(cost(z), 1))
    one = sum(min(cost(z), 1) if z in CELL else -cost(z) for z in WORDS)
    assert strict == 10 and double == Fraction(299, 32) and one < 0
    print("event, double cap, full outside", strict, double, one)
    print("failing identification", transversal())
