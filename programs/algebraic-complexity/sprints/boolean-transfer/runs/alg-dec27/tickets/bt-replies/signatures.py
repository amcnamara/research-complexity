"""Exact checks of the conditional two-label law and of local selector degrees."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb


# In dimension two the invertibles have two distinct nonzero rows.
GL = tuple(permutations((1, 2, 3), 2))


def row(x, a):
    return (a[0] if x & 1 else 0) ^ (a[1] if x & 2 else 0)


def bit(x, y, a):
    return (row(x, a) & y).bit_count() % 2


def laws():
    # Absorb the other invertibles into arbitrary nonzero row and
    # column vectors, which can differ on the two paths.
    total = 0
    for u, v, s, t in product(range(1, 4), repeat=4):
        outcomes = Counter((bit(u, v, a), bit(s, t, b))
                           for a, b in product(GL, repeat=2))
        assert outcomes == {(0, 0): 4, (0, 1): 8, (1, 0): 8, (1, 1): 16}
        total += sum(outcomes.values())
    unconditional = Counter(bit(u, v, a)
                            for u, v, a in product(range(4), range(4), GL))
    assert Fraction(unconditional[1], unconditional.total()) == Fraction(3, 8)
    # Reusing the same random matrix for two distinct tuple addresses
    # would invalidate the pair law.
    assert {bit(1, 2, a) ^ bit(1, 2, a) for a in GL} == {0}
    print("conditional pairs, unconditional cases", total, unconditional.total())


def frequencies():
    # Use integer masses. For GL(2,2), beta is 2/3 conditional and
    # 3/8 unconditional. A mask of bit indices specifies the calls
    # preceding j, independently of their order inside the prefix.
    for p, q in ((2, 3), (3, 8)):
        counts = [p**s.bit_count() * (q-p)**(9-s.bit_count()) for s in range(512)]
        assert sum(counts) == q**9
        assert sum(counts[1:]) == q**9 - (q-p)**9
        cases = 0
        for prefix in range(512):
            for j in range(9):
                if prefix >> j & 1:
                    continue
                d = prefix.bit_count()
                hit = sum(n for s, n in enumerate(counts)
                          if not s & prefix and s >> j & 1)
                assert hit == p * (q-p)**d * q**(8-d)
                cases += 1
        assert cases == 9 * 256
        print("bit probability, prior subset and next bit tests",
              Fraction(p, q), cases)


def selector(k, a, i, mask):
    before = (mask & ((1 << i)-1)).bit_count()
    return (mask >> i & 1) * (sum(comb(before, j) * comb(j, a)
                                   for j in range(k)) % 2)


def positions():
    tests = 0
    for k in range(1, 6):
        for mask in range(1 << 8):
            if mask.bit_count() > k:
                continue
            ordered = [i for i in range(8) if mask >> i & 1]
            for a in range(k):
                for i in range(8):
                    assert selector(k, a, i, mask) == int(ordered[a:a+1] == [i])
                    tests += 1
    # The third enabled row is the sole one compatible with a neighbor.
    # At cap two the positional truncation does not see that row.
    wrong = (0, 1, 2)[:2]
    assert 2 not in wrong
    # A polynomial extension also need not compute literal truncation.
    assert [selector(2, a, 2, 7) for a in range(2)] == [1, 0]
    print("legal selector checks and two dense controls", tests)


if __name__ == "__main__":
    laws()
    frequencies()
    positions()
