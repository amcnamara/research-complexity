"""Finite checks of certificate exposure and of two sign losses.

Integers count whole words, no rounding of small probabilities.
"""
from itertools import product


def partitions(n):
    return [[sum(1 << x for x in range(1 << n) if (x & fixed) == a)
             for a in range(1 << n) if a & ~fixed == 0] for fixed in range(1 << n)]


def check(n=3):
    # A bitset represents a set of words. A cell with fixed bits indexed
    # by 'fixed' is specified just by assignment a on those bits.
    parts = partitions(n)
    all_words = (1 << (1 << n))-1
    levels = []
    for c in range(n+1):
        cubes = [q for j, cells in enumerate(parts) if j.bit_count() <= c for q in cells]
        levels.append(cubes)
    # For each Boolean map and c, accept as winners ALL words with
    # some width-c certificate. Charge precisely the negatives in the map.
    pairs = []
    for f in range(all_words+1):
        last = -1
        for c, cubes in enumerate(levels):
            good = 0
            for q in cubes:
                if not q & ~f:
                    good |= q
            if good != last:
                pairs.append((f, good, c))
            last = good
        assert last == f
    cases = tight = 0
    for g in range(all_words+1):
        for t in [1, 2, 3]:
            # Each bit independently kept fixed with probability t/4.
            mass = sum(t**j.bit_count() * (4-t)**(n-j.bit_count()) *
                       sum(abs((c & g).bit_count()-(c & ~g).bit_count()) for c in cs)
                       for j, cs in enumerate(parts))
            for f, good, c in pairs:
                alpha = (g & good).bit_count()
                beta = (f & ~g).bit_count()
                lhs = alpha * t**c * 4**(n-c)
                rhs = mass + beta * 4**n
                assert lhs <= rhs
                tight += (lhs == rhs and lhs > 0)
                cases += 1
    return cases, tight


def weighted(n=3):
    parts = partitions(n)
    trials = 0
    for labels in product((-3, 0, 5), repeat=1 << n):
        # Signed laws with omissions and unequal weights.
        def val(c):
            return sum(w for i, w in enumerate(labels) if c >> i & 1)

        mass = sum(abs(val(c)) for cs in parts for c in cs)
        for c in (1, 2):
            # Each negative bit test is a valid one-bit literal here.
            for j in range(1, 1 << n):
                if j.bit_count() != c:
                    continue
                f = [x for x in range(1 << n) if not x & j]
                alpha = sum(max(0, labels[x]) for x in f)
                beta = sum(max(0, -labels[x]) for x in f)
                assert alpha * (1 << (n-c)) <= mass + (1 << n) * beta
                trials += 1
    return trials


def parity(n=8):
    # Every cell with a free variable has balanced signs. The only
    # contribution comes from fixing all n variables.
    labels = [(-1)**i.bit_count() for i in range(1 << n)]
    total = 0
    for fixed in range(1 << n):
        sums = [0] * (1 << n)
        for i, sign in enumerate(labels):
            sums[i & fixed] += sign
        total += sum(map(abs, sums))
    assert total == 1 << n
    return total


if __name__ == "__main__":
    print("truth tables, equality with positive charge", check())
    print("weighted tests", weighted())
    print("parity total imbalance at eight bits", parity())
