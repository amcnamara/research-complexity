"""Finite checks for the common-batch selection in the fourth audit."""
from itertools import product
from random import Random


def signature(indices, weights):
    return (len(indices), *(sum(row[i] for i in indices) for row in weights))


def halves(weights, pool):
    # For tiny multisets, pair disjoint subcollections with equal sums.
    left, right = set(), set()
    remaining = set(pool)
    while remaining:
        seen = {(0,) * (1 + len(weights)): set()}
        for i in sorted(remaining):
            updates = {}
            for subset in seen.values():
                x = subset | {i}
                key = signature(x, weights)
                if key in seen:
                    y = seen[key]
                    assert x - y and y - x
                    left.update(x - y)
                    right.update(y - x)
                    remaining.difference_update(x ^ y)
                    break
                updates[key] = x
            else:
                seen.update(updates)
                continue
            break
        else:
            assert len(seen) == 2 ** len(remaining)
            break
    assert left | right | remaining == set(pool)
    assert len(left) + len(right) + len(remaining) == len(pool)
    assert signature(left, weights) == signature(right, weights)
    return left, remaining


def exercise(weights, lengths):
    count = len(lengths)
    all_ids = list(range(count))
    # Keep the lightest quarter before matching signatures.
    pool = sorted(all_ids, key=lengths.__getitem__)[:count // 4]
    assert 4 * sum(lengths[i] for i in pool) <= sum(lengths)
    left, remaining = halves(weights, pool)
    cap = 1
    for value in signature(pool, weights):
        cap *= 1 + value
    d = (cap - 1).bit_length()
    assert len(remaining) <= d
    assert 2 * len(left) + d >= len(pool)
    for row in weights:
        assert 2 * sum(row[i] for i in left) <= sum(row)
    return len(left)


def main():
    rng = Random(184842)
    trials = nontrivial = chosen = 0
    for width in (1, 2, 3, 5):
        for repeat in range(35):
            count = 64 + 4 * (repeat % 9)
            rows = [[rng.randrange(3) for _ in range(count)] for _ in range(width)]
            # Some large single-owner costs, empty columns, and uneven occupancy.
            if repeat % 2:
                rows[0][repeat] += 2**20
            if repeat % 5 == 0:
                rows[-1] = [0] * count
            keep = exercise(rows, [rng.randrange(10) for _ in range(count)])
            trials += 1
            nontrivial += keep > 0
            chosen += keep
    # The two legal subcollections in a split need not be interchangeable
    # column by column if we compare only their *total* weight.
    unsafe = 0
    for a,b,c,d in product(range(5), repeat=4):
        if a+b == c+d and (a > c or b > d):
            unsafe += 1
    assert nontrivial and unsafe
    print("cases", trials, "nonempty", nontrivial, "kept", chosen,
          "unsafe scalar matches", unsafe)


if __name__ == "__main__":
    main()
