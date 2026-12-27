"""Independent checks of the height separator and the two layouts."""
from itertools import combinations, product
from random import Random


def lanes(r, m):
    T = r - 2 * m + 1
    for i in range(m):
        p = [(0, 2 * i)]
        for t in range(T):
            p.extend([(t, t + 2 * i + 1), (t + 1, t + 2 * i + 1)])
        yield p


def check(paths, r, L, mixed, samples):
    start = {p[0] for p in paths}
    end = {p[-1] for p in paths}
    pts = [v for p in paths for v in p]
    assert len(set(pts)) == len(pts)
    assert all(0 <= x < r and 0 <= y < r for x, y in pts)
    assert all(abs(x - u) + abs(y - v) == 1
               for p in paths for (x, y), (u, v) in zip(p, p[1:]))
    T = paths[0][-1][0]
    B = L + 2 * len(paths) - 1 if mixed else L
    assert B < T
    assert all(p[0][0] == 0 and p[-1][0] == T for p in paths)
    internal = [v for v in pts if v not in start | end]

    def adjacent(u, v):
        return abs(u[0] - v[0]) <= L or (mixed and abs(u[1] - v[1]) <= L)

    # All potential overlaps are allowed at once, in either orientation.
    if mixed:
        for col in range(r):
            hs = [x for x, y in pts if col <= y <= col + L]
            assert not hs or max(hs) - min(hs) <= B
    max_high = (T - 1) // B - 1
    if samples is None:
        tests = (a for n in range(max_high + 1) for a in combinations(internal, n))
    else:
        tests = samples(internal, max_high)
    count = 0
    for a in tests:
        hs = sorted([0, *(v[0] for v in a), T])
        assert any(x + B < y for x, y in zip(hs, hs[1:]))
        # Flood all hyperedges of permitted width from all starts.
        unseen = set(a) | end
        active = list(start)
        while active:
            cur = active.pop()
            now = {v for v in unseen if adjacent(cur, v)}
            assert now.isdisjoint(end)
            active.extend(now)
            unseen -= now
        count += 1
    return count


def layouts():
    rng = Random(271227)

    def test_sets(internal, bound):
        for _ in range(5):
            yield rng.sample(internal, rng.randint(0, bound))
        yield rng.sample(internal, bound)

    total = [0, 0]
    # Exhaust all small high sets below the gap threshold.
    for r in range(4, 9):
        total[0] += check([[(x, 0) for x in range(r)]], r, 1, False, None)
        total[1] += check(list(lanes(r, 1)), r, 1, True, None)
    for r, L in product(range(6, 51), (1, 2, 3, 4)):
        total[0] += check([[(x, y) for x in range(r)] for y in range(r)],
                          r, L, False, test_sets)
        for m in range(1, 6):
            if r - 2 * m + 1 > L + 2 * m - 1:
                total[1] += check(list(lanes(r, m)), r, L, True, test_sets)
    print("gap checks, horizontal and mixed:", *total)


def contrast():
    # A vertical band can skip every horizontal separator on straight
    # vertical paths. The diagonal path need not be the same path.
    r, L = 13, 1
    straight = [(t, 0) for t in range(r)]
    assert abs(straight[-1][1] - straight[0][1]) <= L
    diagonal = list(lanes(r, 2))
    assert all(min(abs(p[0][0] - q[-1][0]), abs(p[0][1] - q[-1][1])) > L
               for p, q in product(diagonal, repeat=2))
    # One direction can actually bridge the whole height at equality.
    for L in (1, 2, 3, 4):
        for steps in range(2, 10):
            T = L * steps
            high = list(range(L, T, L))
            assert L * (len(high) + 1) == T
            seq = [0, *high, T]
            assert all(y - x <= L for x, y in zip(seq, seq[1:]))
    print("straight-path bypass and 32 equality chains checked")


if __name__ == "__main__":
    layouts()
    contrast()
