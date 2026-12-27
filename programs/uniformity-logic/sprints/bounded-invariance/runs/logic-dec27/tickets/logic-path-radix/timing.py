"""Boundary tests for the two translations. Synthetic hits use an explicit delay."""
from itertools import permutations
from language import Layout
from tiles import stationary


def jump(x, n, r):
    # Add rank x repeatedly, taking one successor after each addition.
    y = x
    for _ in range(r-1):
        y += x
        if y >= n:
            return None
        y += 1
        if y >= n:
            return None
    return y


def reached(h, n, r):
    rank = 0
    for _ in range(h):
        rank = jump(rank, n, r)
        if rank is None:
            return True
    return False


def rank_checks(r):
    for n in range(1, 66):
        for x in range(n):
            y = (x+1)*r-1
            assert jump(x, n, r) == (y if y < n else None)
    sizes = set(range(1, 4097))
    sizes.update(r**e+offset for e in range(1, 17) for offset in (-2, -1, 0, 1))
    cases = 0
    for n in sorted(sizes-{0}):
        for h in range(min(n, 18)+1):
            assert reached(h, n, r) == (n+1 <= r**h)
            cases += 1
    # The first point is the only part of the output allowed to vary.
    for n in range(1, 7):
        for bits in range(1 << n):
            results = set()
            for order in permutations(range(n)):
                colors = [bits >> x & 1 for x in order]
                b = sum(colors)
                results.add(bool(colors[0] and reached(b, n, r) and reached(n-b, n, r)))
            assert (len(results) == 2) == (n+1 <= r**min(b, n-b))
    return cases


def up(delay, r, d):
    assert delay >= 1
    t = r
    while t-1 < delay:
        t *= r
    size = r**d*t*t-1
    assert t//r < delay+1 <= t
    assert size < r**(d+2)*(delay+1)**2
    return size


def down(horizon, r, d):
    # Largest available deadline, or -1 if even time zero is unavailable.
    t = 1
    while r**d*(t*r)**2 <= horizon+1:
        t *= r
    return -1 if t == 1 else t-1


def clock(j):
    return (j+2)**2


def scan_checks(r):
    d = Layout(r, stationary()).d
    assert down(0, r, d) == -1
    for a in range(1, 17):
        t = r**a
        u = r**(d+2*a)-1
        assert down(u-1, r, d) == (t//r-1 if a > 1 else -1)
        assert down(u, r, d) == down(u+1, r, d) == t-1
        assert up(t-1, r, d) == u
        assert up(t, r, d) == (u+1)*r*r-1
        if t >= 3:
            assert up(t-2, r, d) == u
    trials = overshoots = floor_misses = 0
    for mask in range(1 << 10):
        hits = [j for j in range(1, 11) if mask >> (j-1) & 1]
        first = min(hits, default=None)
        for horizon in range(11):
            trials += 1
            positive = False
            if horizon:
                u = up(clock(horizon), r, d)
                positive = any(clock(j) <= down(u, r, d) for j in hits)
                if first == horizon and clock(first) > down(u-1, r, d):
                    floor_misses += 1
            found = False
            if positive:
                assert first is not None
                for j in range(1, horizon+1):
                    assert j <= first
                    if j in hits:
                        found = True
                        break
                overshoots += not found
            assert found == any(j <= horizon for j in hits)
    return trials, overshoots, floor_misses


if __name__ == "__main__":
    rows = []
    print("r rank_checks horizons corrected_overshoots previous_grid_misses")
    for r in range(2, 17):
        row = (rank_checks(r), *scan_checks(r))
        rows.append(row)
        print(r, *row)
    print("total", *(sum(col) for col in zip(*rows)))
