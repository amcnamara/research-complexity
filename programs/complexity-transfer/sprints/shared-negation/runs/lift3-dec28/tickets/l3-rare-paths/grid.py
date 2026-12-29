"""Exact small checks for selecting a rank cell with arbitrary off-cell bits."""
from itertools import product


def grids():
    # Exhaust binary labels on a 3 by 3 grid, including disconnected cells.
    points = list(product(range(3), repeat=2))
    trials = varying = 0
    for word in range(1 << len(points)):
        labels = {v: word >> i & 1 for i, v in enumerate(points)}
        level = {}
        for x, y in points:
            v = x, y
            level[v] = max((level[u] + (labels[u] != labels[v])
                            for u in ((x-1, y), (x, y-1)) if u in level), default=0)
        varying += int(any(len({level[v] for v in points if labels[v] == i}) > 1
                           for i in range(2)))
        for x, y in points:
            z = x, y
            seen = [v for v in points if v[0] <= x and v[1] <= y]
            # Two arbitrary answer wires per label at the current input.
            for a, b in product(range(4), repeat=2):
                flags = (a, b)
                value = {v: 3*level[v] + flags[labels[v]].bit_count() for v in seen}
                score = sum(any(value[v] >= t for v in seen)
                            for t in range(1, 3*max(level.values()) + 3))
                assert score == value[z]
                lv, digit = divmod(score, 3)
                possible = {labels[v] for v in seen if level[v] == lv}
                assert possible == {labels[z]}
                result = flags[possible.pop()]
                for i in (0, 1):
                    assert (((result >> (1-i)) & 1) >= digit) == ((result >> i & 1) == 0)
                trials += 1
    print("cell searches", trials, "grids with varying within-label counts", varying)


def brackets():
    # Compare two lists of encoded binary scalars with a generator.
    # Code 0 denotes the empty list and 3 denotes a pair.
    count = 0
    for seed in product(range(1, 4), repeat=2):
        target = seed.count(3)
        for now in product(range(4), repeat=2):
            above = all(a & b == a for a, b in zip(seed, now))
            below = all(a & b == b for a, b in zip(seed, now))
            if not (above or below):
                continue
            if 0 in now:
                assert not above
            elif now.count(3) == target:
                assert now == seed
            else:
                assert (now.count(3) > target) == above
            count += 1
    print("comparable encoded brackets", count)


if __name__ == "__main__":
    grids()
    brackets()
