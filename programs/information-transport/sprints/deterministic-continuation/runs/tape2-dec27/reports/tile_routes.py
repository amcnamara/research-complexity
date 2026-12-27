"""Replay by ports alone when the source and donor have different walk lengths."""

from collections import Counter, defaultdict
from itertools import product

W, TILES = 4, 3
N = W * TILES
# End below the marker with one last stationary operation.
ROUTE = [*range(N), *range(N - 2, -1, -1), *range(1, N), *range(N - 2, -1, -1)]


def run(word, advance, last):
    """A fixed deterministic controller per (advance, last), starting at the cut."""
    tape = list(word)
    trace = []
    port = (0, 0, 0, 0)  # waypoint, substate, work position, input phase

    def step(i, state, y, write=None, consume=False):
        nonlocal port
        _, _, x, phase = port
        assert abs(x - y) <= 1 and not (consume and phase)
        old = tape[x]
        if write is not None:
            tape[x] = write
        dest = (i, state, y, phase + consume)
        trace.append((port, dest, old, tape[x]))
        port = dest

    for i, x in enumerate(ROUTE):
        assert port[:3] == (i, 0, x)
        y = ROUTE[i + 1] if i + 1 < len(ROUTE) else x
        # A local data-dependent excursion adds actual moves to a visit.
        if tape[x] and x % W in (1, 2):
            step(i, 1, x + 1)
            step(i, 2, x)
        clear = i >= (0, N, last)[x // W]
        if i % 3:
            step(i, 3, x, 0 if clear else None, i == advance)
            step(i + 1, 0, y)
        else:
            step(i + 1, 0, y, 0 if clear else None, i == advance)
    assert port == (len(ROUTE), 0, 0, 1)
    return trace


def record(tile, word, path, u):
    lo, hi = tile * W, (tile + 1) * W
    tape = list(word)
    counts = Counter()
    stop = 0
    while stop < len(path) and sum(tape[lo:hi]) > 1:
        p, q, old, new = path[stop]
        x, y = p[2], q[2]
        assert tape[x] == old
        tape[x] = new
        if x != y:
            counts[max(x, y)] += 1
        stop += 1
    lows = [e for e in range(lo, hi + 1) if counts[e] < u]
    a, b = (lows[0], lows[-1]) if len(lows) > 1 else (lo, lo)
    for x in range(lo, hi):
        if a <= x < b or not word[x]:
            continue
        if lows and x in (lows[0] - 1, lows[-1]):
            continue
        assert min(counts[x], counts[x + 1]) >= u
        assert sum(p[2] == x != q[2] for p, q, _, _ in path[: stop - 1]) >= u - 1
    parts = []
    for i in range(stop):
        if a <= path[i][0][2] < b:
            if parts and parts[-1][1] == i:
                parts[-1][1] += 1
            else:
                parts.append([i, i + 1])
    assert len(parts) <= 2 * u + 1
    # The indices in parts and the global stop are private to this trajectory.
    ports = tuple((path[i][0], path[j - 1][1]) for i, j in parts)
    image = tuple(tape[a:b]) if sum(tape[lo:hi]) <= 1 else None
    outside = word[lo:a] + word[b:hi]
    return (a, b, outside, ports, image), parts, stop


def compare(advance, last, u, totals):
    paths, records = {}, {}
    pools = defaultdict(list)
    for word in product((0, 1), repeat=N):
        path = paths[word] = run(word, advance, last)
        records[word] = [record(t, word, path, u) for t in range(TILES)]
        for t, (key, _, _) in enumerate(records[word]):
            pools[t, key].append(word)
    for ref, path in paths.items():
        mix, edits = [], []
        changes = 0
        for t, (key, parts, stop) in enumerate(records[ref]):
            rows = pools[t, key]
            slot = slice(t * W, (t + 1) * W)
            donor = rows[-1] if rows[0][slot] == ref[slot] else rows[0]
            mix.extend(donor[slot])
            changes += donor[slot] != ref[slot]
            _, take, other_stop = records[donor][t]
            totals["different stop indices"] += stop != other_stop
            for (a, b), (c, d) in zip(parts, take, strict=True):
                edits.append((a, b, paths[donor][c:d]))
                totals["different fragment lengths"] += b - a != d - c
        cursor, assembled = 0, []
        for a, b, insert in sorted(edits):
            assert a >= cursor
            assembled.extend(path[cursor:a])
            assembled.extend(insert)
            cursor = b
        assembled.extend(path[cursor:])
        # Stronger than comparing ports: compare all states, reads and writes.
        assert assembled == paths[tuple(mix)]
        totals["mixtures"] += 1
        totals["multiple changed tiles"] += changes >= 2
        totals["different trajectory lengths"] += len(path) != len(assembled)


def profile():
    tests = 0
    for sites in range(1, 33):
        for length in range(1, 25):
            total = sites * length
            # Fill one list before the next to minimize the number still due.
            live = [sites - j // length for j in range(1, total + 1)]
            quarter = total // 4
            assert all(2 * x >= sites for x in live[:quarter])
            tail = 0
            for a in range(total + 1, -1, -1):
                if a < total:
                    tail += live[a]
                rem = max(0, total - a)
                assert 2 * length * tail >= rem * (rem - 1)
                assert 2 * tail >= sites * max(0, quarter - a)
                tests += 1
    return tests


if __name__ == "__main__":
    totals = Counter()
    for args in product((1, 3, 16), (2 * N, 100), (2, 3)):
        compare(*args, totals)
    assert all(totals.values())
    print(dict(totals))
    print("area and marker cases", profile())
