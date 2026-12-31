"""Two-column controls for the cut readout. Integer units of one half."""
from itertools import combinations, product


def rank(rows):
    rows = tuple(rows)
    if any(a*d != b*c for (a, b), (c, d) in combinations(rows, 2)):
        return 2
    return int(any(a or b for a, b in rows))


def controls():
    masks = tuple({i for i in range(3) if m >> i & 1} for m in range(8))
    count = 0
    for raw in product(range(3), repeat=6):
        # Exact hypothesis of robustness to dropping arbitrary entries below one.
        choices = ((0, 1) if v == 1 else (v,) for v in raw)
        if not all(rank(zip(z[::2], z[1::2])) == 2 for z in product(*choices)):
            continue
        pay = tuple(zip(raw[::2], raw[1::2]))
        for near in masks:
            if any(max(row) >= 2 and i not in near for i, row in enumerate(pay)):
                continue
            for pool in masks:
                eligible = [any(pay[i][j] >= 2 for i in pool) for j in range(2)]
                selected = [tuple(x if eligible[j] else 0 for j, x in enumerate(pay[i]))
                            for i in pool]
                assert rank(selected) + len(near - pool) >= 2
                count += 1
    return count


if __name__ == "__main__":
    print("selective rank checks", controls())
    # Repeated identity blocks give high per-source rank and only two physical rows.
    for sources in range(1, 11):
        for cap in range(1, sources + 1):
            cut = min(2*(sources-x) + 2*min(cap, x) for x in range(sources+1))
            assert cut == 2*cap
    print("shared identity cuts", 55)
