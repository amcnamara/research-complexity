"""Finite controls for the input separation and the two outgoing read banks."""

from collections import Counter
from itertools import product


def packed(xs):
    return sum(x << i for i, x in enumerate(xs))


def select(mask, indices):
    return packed((mask >> i) & 1 for i in indices)


def path_test():
    # Four parity positions and four extraction rows. Two data bits enter in
    # different columns of two separated rows. Both queries can name either.
    parity = packed([0, 1, 1, 0])
    permutation = (3, 1, 1, 3)
    trials = 0
    for data in range(4):
        extraction = (0, (data >> 1) << 1, 0, data & 1)
        second = select(parity, extraction)
        third = select(second, permutation)
        assert third & 3 == data
        for queries in product(range(2), repeat=2):
            fourth = select(third, queries)
            assert fourth == select(data, queries)
            # Each clock value and every data word, including invalid ones.
            expected = [(0, 0, 0, 0, 0), (1, parity, 0, 0, 0),
                        (3, parity, second, 0, 0), (7, parity, second, third, 0),
                        (15, parity, second, third, fourth)]
            found = set()
            # Evaluate the indexed blocks at all possible inputs once.
            look = [[select(w, ix) for w in range(16)]
                    for ix in (extraction, permutation, queries)]
            for clock in range(16):
                c = (2 * clock + 1) & 15
                back_clock = c & (c >> 1)
                for a, b, h, out in product(range(16), range(16), range(16), range(4)):
                    w = (clock, a, b, h, out)
                    y = (c, parity, look[0][a], look[1][b], look[2][h])
                    back = (back_clock, parity if c & 2 else 0,
                            y[2] if c & 4 else 0, y[3] if c & 8 else 0, 0)
                    if back == w:
                        found.add((w, y))
                trials += 16 ** 3 * 4
            assert found == set(zip(expected, expected[1:]))
    print("Clock and register words", trials)


def configuration(queries, data):
    # Permute within two pairs using one live variable per pair.
    # Each of the three repetitions gives an additional physical use.
    for _ in range(3):
        for i in range(4):
            high = (i >> 1) ^ queries[0]
            low = (i & 1) ^ data[i >> 1]
            enable = queries[1] if i < 2 else data[2]
            # Disabled addresses need an all-ones low index. Use independent
            # always-enabled pairs for the variable indices and disjoint
            # conditional singletons for the null-code test.
            yield (1, 2 * high + low)
            yield (enable, 4 + i if enable or i == 3 else 7)


def checks():
    trials = 0
    for queries in product(range(2), repeat=2):
        for data in product(range(2), repeat=3):
            live = list(configuration(queries, data))
            zero = list(configuration(queries, (0,) * 3))
            one = list(configuration(queries, (1,) * 3))
            for reads in (zero, one, live):
                assert max(Counter(index for a, index in reads if a).values()) <= 3
            for j, target in enumerate(live):
                i = (j // 2) % 4
                variable = 2 if j % 2 else i // 2
                assert target == (one if data[variable] else zero)[j]
                for prefix in range(7):
                    active, index = target
                    # Each zero of the bank prefix becomes the complemented
                    # enable. The unaltered low bits already implement null.
                    high = prefix if active else 7
                    assert 8 * high + index == (8 * prefix + index if active else 63)
                    trials += 1
    print("Index, enable and prefix trials", trials)


def transports():
    trials = 0
    for x, y, r, s, by_parent in product(range(2), repeat=5):
        actual = x == y and s == x and r == (y if by_parent else s)
        assert actual == (x == y == r == s)
        trials += 1
    print("Shared parent and terminal trials", trials)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    path_test()
    checks()
    transports()
