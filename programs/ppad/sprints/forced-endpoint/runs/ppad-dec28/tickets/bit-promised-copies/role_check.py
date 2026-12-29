"""Finite checks for the adaptive list and one-role slice in roles.md."""
from collections import Counter
from itertools import product


def request(triple, role):
    # Most significant bit is common. Role 0 uses the middle
    # and role 1 the least significant bit.
    return ((triple >> 1) & 2) | ((triple >> (1-role)) & 1)


def filters():
    scores = Counter()
    exact = [0, 0]
    for h in product(range(4), repeat=8):
        best = [0, 0]
        guess = {}
        for a in range(4):
            group = [v for v in range(8) if h[v] == a]
            for r in range(2):
                counts = [0]*4
                for v in group:
                    counts[request(v, r)] += 1
                guess[a, r] = counts.index(max(counts))
                best[r] += max(counts)
        # Each putative filter value predicts at most one entire triple.
        listed = {v for a in range(4) for v in range(8)
                  if all(guess[a, r] == request(v, r) for r in range(2))}
        assert len(listed) <= 4
        assert sum(best) <= 8+len(listed)
        scores[sum(best)] += 1
        for r in range(2):
            exact[r] += int(best[r] == 8)
    assert exact == [24, 24] and max(scores) == 12
    print("filters", sum(scores.values()), "fully recoverable by role", exact,
          "maximum pair hits out of 16", max(scores))
    # A collection allowed to depend on the role can use its pair
    # directly. Each fibre then leaves both values of the unused bit.
    for r in range(2):
        for a in range(4):
            cells = [x for x in range(8) if request(x, r) == a]
            assert len(cells) == 2
            assert len({request(x, 1-r) for x in cells}) == 2


def slices():
    # Three grids of side 2. Coordinates 0 and 1 have the first role.
    # The true cells at a coordinate are all but (1,1). The signed
    # weight is +1 there, and -1 at the excluded cell.
    true = free = negative = 0
    outside = [0]*4
    for row, col in product(range(8), repeat=2):
        point = 1 << (8*row+col)
        err = row & col
        if err == 0:
            true |= point
        if err & 3 and err & 4:
            free |= point
        if err.bit_count() % 2:
            negative |= point
        outside[2*(row >> 2)+(col >> 2)] |= point
    rows = [sum(255 << (8*j) for j in range(8) if (a >> j) & 1)
            for a in range(256)]
    cols = [sum(b << (8*j) for j in range(8)) for b in range(256)]
    count = mixed = cancels = 0
    for u, v in product(rows, cols):
        rect = u & v
        if rect & (true | free) != rect or not rect & true:
            continue
        count += 1
        mixed += int(bool(rect & free))
        signed = rect.bit_count()-2*(rect & negative).bit_count()
        cancels += int(signed < (rect & true).bit_count())
        for seed in outside:
            part = seed & rect
            if part & true:
                assert part & true == part
                assert part & negative == 0
                # Projection on either free 2-by-2 grid is an all-true
                # rectangle with at most two cells.
                assert part.bit_count() <= 4
    assert cancels and mixed
    print("sound rectangles with a hit", count, "including mixed cells", mixed,
          "underestimating hits before slicing", cancels)


if __name__ == "__main__":
    filters()
    slices()
