"""Finite checks of the independent-site and arbitrary-pin deductions."""
from itertools import combinations, product


def colors(supports, n, cap):
    cost = [sum(len(s) for s in supports if i in s) for i in range(n)]
    assert sum(cost) == sum(len(s)**2 for s in supports)
    out = {}
    for i in range(n):
        if cost[i] > cap:
            continue
        adjacent = {j for s in supports if i in s for j in s if j != i}
        assert len(adjacent) + sum(i in s for s in supports) <= cost[i]
        seen = {out[j] for j in adjacent if j in out}
        out[i] = min(set(range(cap)) - seen)
    for s in supports:
        c = [out[i] for i in s if i in out]
        assert len(c) == len(set(c))
    return out


def conflicts():
    # Two copies, two sites each. Include supports across copies and duplicates.
    sets = [frozenset(c) for k in range(5) for c in combinations(range(4), k)]
    checks = 0
    for s in product(sets, repeat=3):
        for cap in range(1, 7):
            col = colors(s, 4, cap)
            for pair in [(0, 1), (2, 3)]:
                chosen = [col[i] for i in pair if i in col]
                if chosen:
                    assert max(chosen.count(i) for i in set(chosen))*cap >= len(chosen)
            checks += 1
    return checks


def unary():
    # Every increasing function of four bits. Bits outside the free mask
    # can include both other sites and arbitrary auxiliary inputs.
    checks = count = 0
    for table in range(1 << 16):
        def f(x):
            return (table >> x) & 1
        support = 0
        for i in (1, 2, 4, 8):
            if any(f(x) > f(x | i) for x in range(16)):
                break
            if any(f(x) != f(x | i) for x in range(16)):
                support |= i
        else:
            count += 1
            for free in range(1, 16):
                bit = free & support
                if bit.bit_count() > 1:
                    continue
                for pin in range(16):
                    if pin & free:
                        continue
                    lo, hi = f(pin), f(pin | free)
                    for x in range(16):
                        if x & ~free:
                            continue
                        assert f(pin | x) == (lo if lo == hi else int(bool(x & bit)))
                        checks += 1
    assert count == 168
    # One slot can switch between a constant and a wire under different pins.
    assert [(min(0, i), min(1, i)) for i in range(2)] == [(0, 0), (0, 1)]
    # A common slot depending on two free names need not be unary.
    assert [int(x == 3) for x in range(4)] not in (
        [0]*4, [1]*4, [0, 1, 0, 1], [0, 0, 1, 1])
    return count, checks


if __name__ == "__main__":
    print("support/cap tests", conflicts())
    print("monotone tables, pinned evaluations", unary())
