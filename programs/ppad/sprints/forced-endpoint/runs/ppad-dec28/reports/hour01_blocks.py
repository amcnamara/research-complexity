"""Finite controls for the parity-block calculation in the first hourly review.

Only integer arithmetic. A scaled pair weight is either 1 or 2, i.e. twice
the absolute weight on that pair. The test ignores graph encoding.
"""

from itertools import combinations, product


def matchings(items):
    """All collections of disjoint pairs, allowing unmatched coordinates."""
    if not items:
        yield ()
        return
    head, *tail = items
    yield from matchings(tail)
    for j, other in enumerate(tail):
        for rest in matchings(tail[:j] + tail[j + 1:]):
            yield ((head, other),) + rest


def sign(word):
    return (-1) ** word.bit_count()


def check_pair():
    # A terminal AND with free complements singles out one of four corners.
    checked = 0
    for i, j in product(range(4), repeat=2):
        light = set(range(4)) - {i, j} if i ^ j == 3 else set()
        weights = [sign(x) * (1 if x in light else 2) for x in range(4)]
        assert sum(map(abs, weights)) >= 6
        atoms = {15}
        for mask in (3, 5, 1 << i, 1 << j):
            atoms |= {a & b for a in atoms for b in (mask, 15 ^ mask)}
        for a in atoms:
            assert abs(sum(w for x, w in enumerate(weights) if a >> x & 1)) <= 2
            checked += 1
    return checked


def block_masks(n, cuts):
    ends = (0, *cuts, n)
    return tuple((1 << b) - (1 << a) for a, b in zip(ends, ends[1:]))


def check_blocks():
    cases = failures_without_protection = 0
    for n in range(1, 7):
        for cuts_size in range(n):
            for cuts in combinations(range(1, n), cuts_size):
                blocks = block_masks(n, cuts)
                k = len(blocks)
                anchors = sum(mask & -mask for mask in blocks)
                parity = [sum(((x & mask).bit_count() % 2) << j
                              for j, mask in enumerate(blocks)) for x in range(1 << n)]
                for matching in matchings(range(n)):
                    pairs = tuple((1 << i) | (1 << j) for i, j in matching)
                    # There are two possible light diagonals. Uniform weights
                    # are already tested by leaving that pair unmatched.
                    for light in product((1, -1), repeat=len(pairs)):
                        hist = [0] * (1 << k)
                        unprotected = [0] * (1 << k)
                        for x, y in enumerate(parity):
                            w = u = 1
                            for mask, diag in zip(pairs, light):
                                v = 1 if sign(x & mask) == diag else 2
                                w *= 2 if mask & anchors else v
                                u *= v
                            hist[y] += w
                            unprotected[y] += u
                            assert sign(x) == sign(y)
                        # The identity for these point indicators extends to
                        # every outer Boolean table by taking linear combinations.
                        assert min(hist) == max(hist) > 0
                        failures_without_protection += min(unprotected) != max(unprotected)
                        cases += 1
    assert failures_without_protection
    return cases, failures_without_protection


if __name__ == "__main__":
    print("pair atoms", check_pair())
    print("block tests and failures without anchor protection", check_blocks())
