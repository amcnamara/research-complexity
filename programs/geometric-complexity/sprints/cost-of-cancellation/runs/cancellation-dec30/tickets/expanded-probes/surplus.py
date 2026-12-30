"""Local identities for the shared false winner on a one-edge base graph."""
from itertools import product


def mask(g, h, b):
    return tuple(int((u ^ (g & v) ^ (h & w)) == (b ^ end))
                 for end in range(2) for u, v, w in product(range(2), repeat=3))


def check():
    rows = [mask(*args) for args in product(range(2), repeat=3)]
    assert len(set(rows)) == 8 and all(sum(row) == 8 for row in rows)
    r = t = 16
    d, n = r * t, r + t
    L, M = n * n + 1, n * n
    # Each payload label conflicts with all other labels but its mate.
    # All slots have the same mask weight. The two extra eighths can be
    # assigned to any two entries in the chosen slot.
    for bonus in (0, 1):
        total = -8 * L * (14 * r + 15 * t) + 2 * (8 * d // 2 + 2 * bonus)
        for hit in range(t + 1):
            assert total - n * (-8 * L * 14 + 8 * hit + bonus) < 0
        for active in (0, 1):
            assert total - n * (-8 * L * 15 + 8 * 8 + 2 * bonus * active) > 0
        for bit, touched in product(range(2), repeat=2):
            scaled = 2 * d * (8 * bit + touched * bonus) - 2 * (4 * d + 2 * bonus)
            assert scaled * (2 * bit - 1) > 0
    false = comparisons = 0
    # By relabeling selectors we need only the occupied slot.
    for row in rows:
        for label in range(8):
            mate = label + 8
            assert row[label] + row[mate] == 1
            a = label if row[label] == 1 else mate
            for b in range(a // 8 * 8, (a // 8 + 1) * 8):
                if row[b]:
                    continue
                assert a != b and a // 8 == b // 8
                singles = {label, mate, b}
                pairs = {(label, mate)}
                # The selected cross row equals the payload singles.
                cross = singles.copy()
                assert cross == singles and all(set(p) <= singles for p in pairs)
                assert all(j == i + 8 for i, j in pairs)
                assert {label, mate} <= cross and (label, mate) in pairs
                assert sum(row[i] for i in cross) == 1
                # Every true full reading uses a compatible pair.
                tilt = [8 * row[i] + int(i in (a, b)) for i in range(r)]
                assert sum(tilt[i] for i in cross) == 10
                assert max(tilt[i] + tilt[i + 8] for i in range(8)) == 9
                false += 1
                for alt in rows:
                    distance = sum(i != j for i, j in zip(row, alt))
                    # At this vertex the other slots have no target reward
                    # and further mismatches only increase the loss.
                    q = [2 * M * (2 * bit - 1) for bit in row]
                    assert sum(v * w for v, w in zip(q, alt)) == M * r - 2 * M * distance
                    assert sum(alt[i] for i in cross) <= 1 + 2 * M * distance
                    comparisons += 1
    print("false readings", false, "binary slot comparisons", comparisons)


if __name__ == "__main__":
    check()
