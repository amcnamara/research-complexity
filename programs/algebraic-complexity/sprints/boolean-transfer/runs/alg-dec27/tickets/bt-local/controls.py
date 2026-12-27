"""Finite checks of paths, footprints and color collisions. No grid evaluator."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


def partitions(n):
    """All partitions as restricted growth strings."""
    def extend(prefix, maximum):
        if len(prefix) == n:
            yield prefix
        else:
            for group in range(maximum + 2):
                yield from extend(prefix + (group,), max(maximum, group))

    yield from extend((), -1)


def check_draws(blocks):
    """Compare an incremental set of isolated indices with the draw definition."""
    footprint = [set(blocks[i:i + 3]) for i in range(0, 9, 3)]
    bound = max(Counter(blocks).values())

    def check(history, used, live):
        seen = [footprint[i] for i in history]
        expected = [
            i for j, i in enumerate(history)
            if all(k == j or seen[j].isdisjoint(v) for k, v in enumerate(seen))
        ]
        assert len(expected) == len(live) and set(expected) == live
        if len(history) == 3:
            return 1
        bad = leaves = 0
        for i, new in enumerate(footprint):
            if new.isdisjoint(used):
                after = live | {i}
                assert len(after) == len(live) + 1
            else:
                bad += 1
                after = {a for a in live if footprint[a].isdisjoint(new)}
                assert 0 <= len(live) - len(after) <= 3
            leaves += check(history + [i], used | new, after)
        assert bad <= 3 * bound * len(history)
        return leaves

    return check([], set(), set())


def extremal_checks():
    # Three previous disjoint paths, then one using a group from each.
    sets = [{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {0, 3, 6}]
    assert max(Counter(g for path in sets for g in path).values()) == 2
    assert all(a.isdisjoint(b) for a, b in combinations(sets[:3], 2))
    assert all(not a.isdisjoint(sets[3]) for a in sets[:3])

    # 24 disjoint copies of K4 with one group per edge. Each index is
    # incident to three groups and each group contains two sites.
    m = 96
    paths = [{tuple(sorted((i, j))) for j in range(i // 4 * 4, i // 4 * 4 + 4)
              if j != i} for i in range(m)]
    assert all(len(p) == 3 for p in paths)
    assert set(Counter(g for p in paths for g in p).values()) == {2}
    bad = sum(bool(a & b) for a, b in product(paths, repeat=2))
    assert bad == 4 * m
    s = Fraction(3, 4)
    moment = (bad + (m * m - bad) * s**2) / (m * m)
    assert moment <= ((1 + s) / 2)**2
    return moment


def pair_checks():
    # Two internal labels, other incident edges pinned to zero.
    states = tuple(product(range(3), repeat=2))
    sharing = 0
    for a, b in combinations(states, 2):
        left, right = (set(col) for col in zip(a, b))
        sharing += min(len(left), len(right)) == 1
        assert 1 <= len(left) <= 2 and 1 <= len(right) <= 2
        # Join local choices only on agreeing internal labels.
        joined = [(l, r) for l, (u, v), r in product(left, (a, b), right)
                  if l == u and r == v]
        assert len(joined) == 2 and set(joined) == {a, b}
    assert sharing == 18
    for q in (2, 4):
        # Colors suffice because two field elements sum to zero iff equal.
        minimum = min(sum(comb(k, 2) for k in Counter(f).values())
                      for f in product(range(q), repeat=len(states)))
        assert minimum == {2: 16, 4: 6}[q]
        collision = Fraction(minimum, comb(len(states), 2))
        assert collision >= Fraction(9 - q, q * 8) >= Fraction(1, 2 * q)
        print(f"q={q}, minimum colliding pairs on nine states = {minimum}/36")


def linear_checks():
    # Images of nonempty binary subset sums for every four-column map.
    n = 4
    for q in (2, 4, 8):
        best = 0
        for colors in product(range(q), repeat=n):
            image = [0]
            for c in colors:
                image += [x ^ c for x in image]
            best = max(best, sum(v != 0 for v in image))
        assert Fraction(best, 2**n - 1) == Fraction(q - 1, q) / (1 - Fraction(1, 2**n))

    # The equality weight coupling two matching edges gives one factor.
    words = range(1, 2**n)
    odd = sum((a & b).bit_count() % 2 for a, b in product(words, repeat=2))
    hit = Fraction(odd, len(words)**2)
    assert hit == Fraction(8, 15) > hit**2
    return hit


if __name__ == "__main__":
    leaves = sum(check_draws(part) for part in partitions(9))
    assert leaves == 21147 * 27
    print(f"partitions = {leaves // 27}, ordered histories = {leaves}")
    print(f"two-draw moment at the sparsity limit = {extremal_checks()}")
    pair_checks()
    print(f"two-edge joint equality hit = {linear_checks()}")
