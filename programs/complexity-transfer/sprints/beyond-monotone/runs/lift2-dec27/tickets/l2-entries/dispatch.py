"""Finite incidence checks for the multi-entry reduction. No search oracle."""

from itertools import product


def full(left, right):
    return all(a & b for a in left for b in right)


def three_to_two():
    # An arbitrary positive and negative membership pattern per input.
    words = list(product(range(1, 4), repeat=2))
    blocks = [(a, b) for a in words for b in words if full(a, b)]
    counts = [0] * 7
    for data in product(blocks, repeat=3):
        crosses = sum(
            full(data[i][0], data[j][1])
            for i in range(3)
            for j in range(3)
            if i != j
        )
        counts[crosses] += 1
    assert not counts[0]
    print("two entries, counts by full ordered crosses", counts, "cases", sum(counts))


def private_free(left, k):
    # Choose one row representative per used entry. A missing tag is safe.
    used = set()
    for e in range(k):
        for i, mask in enumerate(left):
            if (1 << e) & mask:
                used.add(i)
                break
    j = min(set(range(k + 1)) - used)
    return j, left[j]


def route(mask, col):
    # Every mask has at most one internal node, shared on later encounters.
    assert mask & col
    while mask.bit_count() > 1:
        first = mask & -mask
        if first & col:
            return first
        mask ^= first
        assert mask & col
    return mask


def exercise(left, k):
    j, mask = private_free(left, k)
    checks = 0
    for col in range(1, 1 << k):
        if not col & left[j]:
            continue
        chosen = route(mask, col)
        assert chosen.bit_count() == 1 and chosen & col
        assert any(i != j and chosen & row for i, row in enumerate(left))
        checks += 1
    return checks


def all_rows(k):
    count = checks = 0
    for left in product(range(1, 1 << k), repeat=k + 1):
        count += 1
        checks += exercise(left, k)
    internal = sum(1 for m in range(1, 1 << k) if m.bit_count() >= 2)
    assert internal == 2**k - k - 1
    print("entries", k, "row configurations", count, "column checks", checks)


def no_full_cross(k):
    # k dictators and a block of masks missing one bit. Despite the complete
    # diagonal cover, every ordered cross omits some pair.
    blocks = [(1 << i,) for i in range(k)]
    blocks.append(tuple(((1 << k) - 1) ^ (1 << i) for i in range(k)))
    assert all(full(a, b) == (i == j) for i, a in enumerate(blocks)
               for j, b in enumerate(blocks))
    for left in product(*blocks):
        exercise(left, k)


if __name__ == "__main__":
    three_to_two()
    for budget in range(1, 4):
        all_rows(budget)
    for budget in range(3, 11):
        no_full_cross(budget)
    print("no full cross examples for 3 through 10 entries")
