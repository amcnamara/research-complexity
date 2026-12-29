"""Test both controls while weight moves between the two designated groups."""
from collections import Counter
from itertools import product

from checks import coords, row, words


def controls():
    pairs = Counter()
    adverse = misses = 0
    for flags in product(range(4), repeat=6):
        empty = sum((a == 0) << i for i, a in enumerate(flags))
        double = sum((a == 3) << i for i, a in enumerate(flags))
        ones = sum((a == 2) << i for i, a in enumerate(flags))
        weight = sum(a.bit_count() for a in flags)
        if not 4 <= weight <= 8:
            continue
        positions = [i for i, flag in enumerate(flags) if flag]
        # Primal check for the first block, and the possible dual rows.
        first = any(all((flags[i] >> (u >> i & 1)) & 1 for i in range(6))
                    for u in words)
        failing = [x for x in range(8)
                   if not (row(x) & double) and (row(x) & ones).bit_count() % 2]
        assert first == (not empty and not failing)
        if not empty and not first:
            assert 2 * len(failing) * (1 << double.bit_count()) >= 8
        # On no-double patterns the second test asks if no row fits the pins.
        second = bool(double) or all(any((row(x) ^ ones) >> i & 1 for i in positions)
                                     for x in range(8))
        hit = 0
        for u in words:
            parities = {0}
            for i in coords(u):
                parities = {a ^ b for a in parities for b in (0, 1) if flags[i] >> b & 1}
            hit += 1 in parities
        assert second == (bool(double) or bool(hit))
        if not double and second:
            assert (1 << (1 + empty.bit_count())) * hit >= len(words)
            misses += bool(empty)
        if not double and empty and not second:
            adverse += any((u & ones).bit_count() % 2 for u in words)
        pairs[weight - 6, first, second] += 1
    assert misses and adverse
    joint = Counter()
    for (a, x, _), p in pairs.items():
        for (b, _, y), q in pairs.items():
            if 0 <= a + b < 3:
                joint[a * b < 0, x and y] += p * q
    assert len(joint) == 4 and min(joint.values()) > 0
    print("inputs, missing-position successes, zero-fill mistakes",
          sum(pairs.values()), misses, adverse)
    print("joint by (transfer, accepted)", sorted(joint.items()))


def dimensions():
    count = 0
    for J in range(16, 66):
        N = max(1 << 20, 16 * J)
        M = 16 * N
        for G in range(16, min(J, 20) + 1):
            for b in (0, G - 1, G):
                units = M - 5 * J
                filler = M - 4 * J - b
                assert units + J + b + 8 * J + filler == 2 * M
                assert 7 * J + units == M + 2 * J
                assert 7 * J <= N + 3 * J
                assert 3 * (filler - 7 * J) > M and 3 * units > M
                for d in range(G):
                    assert units + J + 4 * J + d == M + d
                    assert 5 * J + d < 6 * J
                    count += 1
    print("combined matrix counts", count)


if __name__ == "__main__":
    controls()
    dimensions()
