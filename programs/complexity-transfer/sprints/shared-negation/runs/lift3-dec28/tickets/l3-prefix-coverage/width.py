"""Finite structural checks. All labels have a one-bit head and one-bit tail.
No systems or large circuit instances are constructed.
"""

from itertools import combinations, product


def parity(x):
    return x.bit_count() % 2


def row(values):
    return {(j, (x >> j) & 1) for x in values for j in range(3)}


def table(values, head, tail):
    return {(parity(x & head), parity(x & tail), j, (x >> j) & 1)
            for x in values for j in range(3)}


def route(values, head, old, new, offset):
    cells = {}
    for x in values:
        label = parity(x & head), parity(x & old)
        cells.setdefault(label, []).append(x)
    ans = set()
    for (h, _), contents in cells.items():
        shifted = [x ^ offset for x in contents]
        flags = row(shifted)
        out = {0}
        for j in range(3):
            if new & (1 << j):
                out = {a ^ b for a in out for coord, b in flags if coord == j}
        ans.update((h ^ parity(offset & head), t, j, b)
                   for t in out for j, b in flags)
    return ans


def labels():
    cases = miss = collide = 0
    for pair in combinations(range(8), 2):
        for head, new, offset in product(range(8), repeat=3):
            truth = table([x ^ offset for x in pair], head, new)
            all_routes = []
            for old in range(8):
                routed = route(pair, head, old, new, offset)
                assert truth <= routed
                distinct = len({(parity(x & head), parity(x & old)) for x in pair})
                if distinct == 2:
                    assert routed == truth
                else:
                    collide += 1
                miss += truth != routed
                all_routes.append(routed)
            assert set.intersection(*all_routes) == truth
            cases += 1
    return cases, collide, miss


def prices():
    tested = guards = fits = 0
    for g in (2, 3, 5, 8, 16, 25):
        M = 12 * g
        R = M + 2 * g
        for r in sorted({1, 2, g // 2, g, g + 2}):
            for y, nul in product(range(M, M + g), range(g, 7 * g + 1)):
                rho = y - nul
                dim = R - rho
                for b in range(M - 7 * g, M + g):
                    lo, hi = R - b + r, R - M + 7 * g + r
                    if rho >= b:
                        assert dim <= lo - r
                    if rho <= b - 2 * r:
                        assert lo <= dim - r <= hi
                        guards += 1
                        continue
                    for a in range(max(M, b), y + 1):
                        l = max(0, a - b - r)
                        assert nul - l <= y - a + 3 * r
                        # Markov at the negative call, with denominators cleared.
                        assert (2**l + 2**nul - 1) * 2**r <= 2**(1 + l + y - a + 4*r)
                        tested += 1
                        if a == y and rho == b:
                            assert (l == 0 or l + r <= nul) and nul - l <= r
                            fits += 1
    return tested, guards, fits


def surplus():
    total = 0
    for e in range(10):
        for s in range(14):
            for w in range(max(0, s - e), s + 1):
                for r in range(1, 6):
                    H, d = 4 * r, 5 * r + 6
                    for R in range(max(0, s - e - H), s + 1):
                        lower = max(0, min(w, R + d) - r)
                        assert s + d - lower <= e + d + r
                        total += 1
    return total


def merged():
    hits = assignments = failures = 0
    for e in range(1, 8):
        # One coordinate in each pair is chosen. Row L meets both.
        picks = [sum(1 << (2 * i + x) for i, x in enumerate(xs))
                 for xs in product((0, 1), repeat=e)]
        for x, y in combinations(picks, 2):
            z = x ^ ((x ^ y) & -(x ^ y))
            assert parity(x) == parity(y) != parity(z)
            assert not ((z ^ x) & (z ^ y))
            hits += 1
        if e <= 3:
            for f in product(range(2**(e - 1)), repeat=len(picks)):
                assert len(set(f)) < len(picks)
                assignments += 1
        D = 2**e
        for trials in range(1, 101, 2):
            for bad in range(trials // 2 + 1):
                assert 4 * (bad * D + (trials - bad) * (D // 2)) < 3 * trials * D
                failures += 1
    return hits, assignments, failures


if __name__ == "__main__":
    print("routes, colliding sources, extra outputs", labels())
    print("passing guesses, forced guards, exact fits", prices())
    print("surplus cases", surplus())
    print("arm pairs, nonlinear labels, vote bounds", merged())
