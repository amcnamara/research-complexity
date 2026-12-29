"""Author checks for marker blocks. Cells are bit positions 4 * row + column."""

from collections import Counter
from functools import cache
from random import Random

ALL = (1 << 16) - 1


def members(mask):
    return [i for i in range(16) if mask >> i & 1]


NEIGHBORS = [
    sum(1 << j for j in range(16) if i // 4 != j // 4 and i % 4 != j % 4)
    for i in range(16)
]


@cache
def grid(live):
    cells = members(live)
    rows = {z // 4 for z in cells}
    cols = {z % 4 for z in cells}
    active = sum(1 << z for z in cells if NEIGHBORS[z] & live)
    return len(rows), len(cols), active


def grids():
    counts = Counter()
    for live in range(1, ALL + 1):
        rows, cols, active = grid(live)
        if min(rows, cols) < 3:
            continue
        counts["wide"] += 1
        assert active and (live ^ active).bit_count() <= 1
        for start in members(active):
            reached = 1 << start
            for step in range(1, 4):
                for u in members(reached):
                    reached |= NEIGHBORS[u] & live
                if reached == active:
                    counts["distance_" + str(step)] += 1
                    break
            assert reached == active
        for u in members(active):
            assert not grid(live ^ (1 << u))[2] & ~active
    return counts


def pack(value, D):
    t = (D + 1).bit_length()
    signal = (1 << t) - 1
    blocks = [(value >> j) & signal for j in range(0, D, t)]
    forbidden = {signal} | {signal ^ z for z in blocks}
    mask = next(k for k in range(1 << t) if k not in forbidden)
    code = [mask] + [z ^ mask for z in blocks]
    code += [0] * (-len(code) % 16)
    assert signal not in code
    return t, code


def decode(code, t, D):
    return sum((z ^ code[0]) << (i * t) for i, z in enumerate(code[1:])) % (1 << D)


def update(u, p, y):
    return ((1 << u) if y & ~p else 0) | (NEIGHBORS[u] if p & ~y else 0)


def possible(u, x, p, y):
    if u == x:  # both helpers give zero
        return not (y & ~p)
    if NEIGHBORS[u] >> x & 1:  # both give one
        return not (p & ~y)
    return True


def blocks():
    count = 0
    for t in range(1, 5):
        signal = (1 << t) - 1
        for u in range(16):
            for x in range(16):
                for banned in (False, True):
                    if x == u and banned:
                        continue
                    for z in range(signal):
                        p = signal if banned else z
                        for y in range(signal + 1):
                            if not possible(u, x, p, y):
                                continue
                            added = update(u, p, y)
                            assert not added >> x & 1
                            assert y != signal or (x != u and (banned or added >> u & 1))
                            assert y == z or banned or added
                            if banned and y != signal:
                                assert added & NEIGHBORS[u] == NEIGHBORS[u]
                            count += 1
    return count


def reported(rule, p, b, c, signal):
    # A fixed function of the three values, consistent across identical labels.
    mask = (4 * b + 2 * c)
    low = rule >> mask & 1
    high = rule >> (mask + 1) & 1
    return (p if high else 0) | (signal ^ p if low else 0)


def verify(D, value, x, mode, rng=None):
    """Simulate the delayed controller. A stored exclusion set abbreviates replay."""
    t, code = pack(value, D)
    signal = (1 << t) - 1
    M = len(code) // 16
    data = code + [0] * 48
    live, accepted = ALL, []
    rounds = deletions = 0
    # Two adversarial runs. One leaves the true cell isolated. The other
    # creates a path of length three from cell 1 to cell 0.
    target = sum(1 << u for u in [0, 1, 2, 4, 9])
    todo = []
    if mode == "delay":
        assert x == 0 and not value and M > 1
        todo = members(ALL ^ target)
    if mode == "isolated":
        assert value and x == 0
        todo = members(NEIGHBORS[x])
    delayed = False
    while True:
        rows, cols, active = grid(live)
        assert live >> x & 1
        # A proposed helper prefix plus its bank covers exactly one row/column.
        if min(rows, cols) <= 2:
            prefixes = {z // 4 if rows <= 2 else z % 4 for z in members(live)}
            assert (x // 4 if rows <= 2 else x % 4) in prefixes and len(prefixes) <= 2
            break
        slots = members(active)
        slots += [slots[0]] * (16 - len(slots))
        H = 0
        c = len(accepted) // 16
        stretch = []
        marked = None
        for r in range(1, M - c + 4):
            rounds += 1
            report, additions = [], 0
            index = 16 * (c + r - 1)
            for i, u in enumerate(slots):
                z = data[index + i]
                p = signal if H >> u & 1 else z
                b, col = int(u // 4 != x // 4), int(u % 4 != x % 4)
                if isinstance(mode, int):
                    y = reported(mode, p, b, col, signal)
                elif mode == "noise":
                    y = rng.randrange(signal + 1)
                    if b == col:
                        y = y | p if b else y & p
                elif todo:
                    y = signal if r == M - c + 3 and u == todo[0] else p
                elif mode == "isolated":
                    y = 0
                elif mode == "delay" and not delayed:
                    if r == M - c and u == 1:
                        y = 1  # inject one error in the final data round
                    elif p == signal and not (b and col):
                        y = signal - 1  # hide every marker that can still be hidden
                    else:
                        y = p
                else:
                    y = p
                assert possible(u, x, p, y)
                report.append(y)
                additions |= update(u, p, y)
                if y == signal and marked is None:
                    marked = u
            H |= additions & active
            assert not H >> x & 1
            stretch.extend(report)
            if marked is not None:
                assert marked != x
                if todo:
                    assert marked == todo.pop(0)
                elif mode == "delay" and not delayed:
                    assert live == target and marked == 9 and r == M - c + 3
                    delayed = True
                accepted.extend(stretch[:16 * max(0, r - 4)])
                live ^= 1 << marked
                deletions += 1
                break
        if marked is None:
            accepted.extend(stretch[:16 * (M - c)])
            assert len(accepted) == len(code)
            candidate = decode(accepted, t, D)
            isolated = live ^ active
            assert isolated.bit_count() <= 1
            assert candidate == value or isolated >> x & 1
            if mode == "isolated":
                assert isolated == 1 and candidate != value
            break
        assert len(accepted) < len(code)
        if grid(live)[2] >> x & 1:
            assert accepted == code[:len(accepted)]
    assert not todo and (mode != "delay" or delayed)
    assert rounds <= M + 4 * deletions + 3 <= M + 67
    assert 16 * t * rounds <= D + 1089 * t
    return deletions


def conditioned():
    # S and T have the same size, with the lower indices representing members.
    checks = 0
    for a in range(2, 7):
        n = 1 << a
        for k in range(1, a):
            m = 1 << (a - k)
            for excluded in range(m, n):
                support = both = left = right = fresh = 0
                for u in range(n):
                    for v in range(n):
                        first = u < m or v < m
                        bc = u >= m
                        cc = v >= m and v != excluded
                        support += first
                        both += u < m and v < m
                        left += first and bc
                        right += first and cc
                        fresh += bc and cc
                        assert not (first and bc and cc)
                assert support == 2 * m * n - m * m and both == m * m
                assert left == (n - m) * m and right == (n - m - 1) * m
                assert fresh == (n - m) * (n - m - 1)
                checks += 1
    return checks


def main():
    print("conditioning", conditioned())
    print("grids", dict(sorted(grids().items())))
    print("legal blocks", blocks())
    checked = 0
    for D in range(1, 15):
        for value in range(1 << D):
            t, code = pack(value, D)
            assert decode(code, t, D) == value
            checked += 1
    print("short words", checked)
    rng = Random(6219)
    cases = Counter()
    for n in (32, 256, 1024, 4096):
        for a in (n, n - 1):
            D = a - ((n * n).bit_length() - 1) + 1
            assert 2 * (1 << (a - D)) == n * n
            for x in range(16):
                for r in range(64):
                    rule = 128 + 2 * r  # all six mixed outputs are free
                    verify(D, rng.getrandbits(D), x, rule)
                    cases["consistent"] += 1
                for _ in range(10):
                    verify(D, rng.getrandbits(D), x, "noise", rng)
                    cases["noise"] += 1
            assert verify(D, 1 << (D - 1), 0, "isolated") == 9
            cases["isolated"] += 1
            if D >= 256:
                assert verify(D, 0, 0, "delay") == 12
                cases["delay"] += 1
    print("whole schedules", dict(sorted(cases.items())))


if __name__ == "__main__":
    main()
