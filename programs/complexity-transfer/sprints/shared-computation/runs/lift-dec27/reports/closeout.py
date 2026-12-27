"""Exhaustive local checks for the charged-component and port comparisons.

No external inputs are required. Run with python3 -B closeout.py.
"""
from collections import Counter
from itertools import product


def missed(a, b, source, owner, t_owner=1, t_other=1):
    """Both tests for a single reversed implication fail.

    The private word owning the zero at the successor is placed first.
    """
    left, right = (a, b) if owner == 0 else (b, a)
    left_passes = left[source] and t_owner and not left[(source + 1) % 4]
    right_passes = right[source] and t_other
    return not left_passes and not right_passes


def copy_checks():
    # Four named links with either orientation. Repetition has no effect.
    ports = list(product(range(4), range(2)))
    masks = [[p for j, p in enumerate(ports) if mask >> j & 1]
             for mask in range(1, 1 << len(ports))]
    totals = Counter()
    for a, b in product(product((0, 1), repeat=4), repeat=2):
        z = [x * y for x, y in zip(a, b)]
        drops = {i for i in range(4) if z[i] > z[(i + 1) % 4]}
        for tests in masks:
            if not all(missed(a, b, i, side) for i, side in tests):
                continue
            # With each t equal to one, a named source must be zero.
            # A one elsewhere must encounter a descent by the first named source.
            end = tests[0][0]
            assert z[end] == 0
            for start, bit in enumerate(z):
                if bit:
                    assert any((start + j) % 4 in drops
                               for j in range((end - start) % 4))
            totals["descent" if drops else "all zero"] += 1
        # Drop the enforcer assumption and test both bits of t independently.
        for (i, side), own, other in product(ports, range(2), range(2)):
            if z[i] and missed(a, b, i, side, own, other):
                assert other == 0
                totals["forced helper orientation"] += 1
    assert totals == {"all zero": 1569, "descent": 1522,
                      "forced helper orientation": 768}
    return totals


def port_checks():
    # A whole rectangle for one wrong word is stronger than a vertex label.
    sides = [[i for i in range(8) if mask >> i & 1] for mask in range(1, 256)]
    counts = Counter()
    words = [set(), set()]
    for left, right in product(sides, repeat=2):
        image = {i & j for i in left for j in right}
        if len(image) != 1:
            continue
        word = image.pop()
        charge = 1 - word.bit_count() % 2
        words[charge].add(word)
        counts[charge] += 1
        for k in range(3):
            if word >> k & 1:
                assert all(i >> k & 1 for i in left + right)
            else:
                assert any(all(not (i >> k & 1) for i in side)
                           for side in (left, right))
    ports = [sum(2 ** (3 - x.bit_count()) for x in group) for group in words]
    assert counts == {0: 112, 1: 668} and ports == [13, 14]
    return counts, ports


if __name__ == "__main__":
    print("Named links", copy_checks())
    print("Rectangles and ports by charge", port_checks())
    # The generic accounting is tightest at n=2 among n >= 2.
    assert 335 * 3 + 400 * 5 < 1024 * 3
    assert 3 * 325 + 22 <= 1024
