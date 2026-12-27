"""Finite arithmetic and logic checks for the total-edit transition."""
from itertools import product


def padding():
    checked = 0
    for v in range(1, 17):
        for h in range(1, v // 7 + 1):
            totals = set(range(v - h, 8 * (v - h) + 1))
            for base in range(h, 8 * h):  # selector still has room
                for a in range(7 * h + 1, 7 * v + 2):
                    # At fixed a the smallest eligible b is the hardest.
                    b = max(7 * h, 7 * v + 1 - a)
                    w = max(8 * v - b, base + v - h)
                    assert w - base in totals
                    assert 8 * v - b <= w < v + a
                    for diff in range(8 * h - base):
                        assert w + 1 + diff >= 8 * v - b
                        assert w - diff <= v + a
                        checked += 1
    return checked


def switches():
    forced = forbidden = ties = 0
    for fy0, fy1, fx0, fx1, gy, gx in product(range(2), repeat=6):
        if fy0 > fy1 or fx0 > fx1 or fy0 > fx0 or fy1 > fx1:
            continue
        if (fy0 if gy else fy1) or not (fx0 if gx else fx1):
            continue
        if gy <= gx:
            assert fx0 or not fy1
            forced += 1
        elif not fx0 and fy1:
            forbidden += 1
    assert forced and forbidden
    for p in range(1, 17):
        for weight, nonempty, positive, d in product(range(18), range(2), range(2), range(2)):
            if positive and (not nonempty or weight > p):
                continue
            if not positive and nonempty and weight < p:
                continue
            if weight == p and d == positive:
                continue
            assert (nonempty and not (weight >= p and (weight > p or d))) == positive
            ties += 1
    return forced, forbidden, ties


if __name__ == "__main__":
    print("weight cases", padding(), "forced, reversed controls, guard", switches())
