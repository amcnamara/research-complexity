"""Finite controls for the layer cover, report replay and blocked scan."""

from itertools import product
from math import comb
from random import Random


def restricted(rows, queries):
    """A singleton tuple is a private table reply. A pair is a public test."""
    n, width = len(rows), len(rows[0])
    public = [[a if len(a) == 2 else None for a in row] for row in rows]
    # Reachable vertices, including both outcomes of each address gate.
    live = [{0}]
    for row in rows:
        live.append({y for s in live[-1] for y in row[s]})

    # Backward path budgets. A test with no future table can be omitted.
    times = []
    future = [False] * width
    depth = runs = [0] * width
    for t in reversed(range(n)):
        row = rows[t]
        future = [len(a) == 1 or any(future[y] for y in a) for a in row]
        if any(future[s] and public[t][s] for s in live[t]):
            times.append(t)
        depth = [int(len(a) == 2) + max(depth[y] for y in a) for a in row]
        runs = [max(runs[y] + int(len(a) == 1 and
                                   (t + 1 == n or public[t + 1][y] is not None))
                    for y in a) for a in row]
    d, k = max(1, depth[0]), max(1, runs[0])
    starts = []
    for t in reversed(times):
        if not starts or starts[-1] + d <= t:
            starts.append(t)
    assert len(starts) <= comb(width + k - 1, width)

    # Only the starts, table replies inside windows, and gap endpoints travel.
    replies, exits = {}, {}
    cursor = 0
    for start in starts + [n]:
        if cursor < start:
            for s in range(width):
                t, y = cursor, s
                while t < start and public[t][y] is None:
                    y = rows[t][y][0]
                    t += 1
                exits[cursor, s] = t, y
        cursor = min(n, start + d)
        for t in range(start, cursor):
            for s in range(width):
                if public[t][s] is None:
                    replies[t, s] = rows[t][s][0]

    for query in queries:
        expected = 0
        for t, row in enumerate(rows):
            a = row[expected]
            expected = a[(query >> t & 1) if len(a) == 2 else 0]
        t = state = 0
        while t < n:
            # The first gate of a gap may itself be an address test in a
            # terminal suffix. Process a zero-length continuation directly.
            if (t, state) in exits:
                t, state = exits[t, state]
                if t == n:
                    break
            a = public[t][state]
            state = replies[t, state] if a is None else a[query >> t & 1]
            t += 1
        assert expected == state
    return len(starts)


def cover_controls(rng):
    kinds = [(0,), (1,), (0, 0), (1, 1), (0, 1)]
    hist = {}
    for cells in product(kinds, repeat=7):
        graph = [(cells[0], (0,)), cells[1:3], cells[3:5], cells[5:]]
        count = restricted(graph, range(16))
        hist[count] = hist.get(count, 0) + 1
    print("four layers, widths at most two, windows", hist)
    for _ in range(500):
        w, n = rng.randrange(2, 7), rng.randrange(8, 65)
        graph = [[tuple(rng.randrange(w) for _ in range(1 + (rng.randrange(5) == 0)))
                  for _ in range(w)] for _ in range(n)]
        restricted(graph, [rng.getrandbits(n) for _ in range(25)])
    print("500 longer layered graphs, 12500 replays")


def layout(n, k):
    low = max(0, (n // (2 * k)).bit_length() - 1)
    size, m = 1 << low, n - low
    q, r = divmod(m, k)
    groups = []
    for j in range(k):
        length = q + (j < r)
        assert length >= 1
        m -= length
        groups.append((length, m + low))
    assert not m and 2 * k * size <= n + 2 * k and 4 * k * size > n
    assert size <= max(c for c, _ in groups)
    return low, size, groups


def scan(n, k, x, i, table, labels):
    low, size, groups = layout(n, k)
    h, high = 1 << n, n - low
    # The sentinel above a prefix encodes its length. Tuples name every
    # stored bit of control. Only the harness sees previous wire reads.
    tag = ("digit", 0, 1, 1)
    seen, z, intervals, last = set(), 0, 0, False
    for t in range(h + 2 * n):
        if labels is not None:
            labels[t].add(tag)
        phase, g, v, ok = tag
        # Resolve a waiting label combinationally before its one read.
        if phase == "wait":
            c, shift = groups[g]
            pos = t - 2 * (n - shift)
            if pos % (1 << (c + shift)) == v << shift:
                phase = "digit" if g + 1 < k else "copy"
                g, v = (g + 1 if phase == "digit" else 0), 1
        if phase in ("digit", "pending"):
            c, shift = groups[g]
            if phase == "digit":
                bit = shift + c - v.bit_length()
                wire = ("i", bit)
                tag = ("pending", g, v * 2 + (i >> bit & 1), ok)
            else:
                bit = shift + c + 1 - v.bit_length()
                wire = ("x", bit)
                ok &= (x >> bit & 1) == (v & 1)
                tag = (("wait", g, v - (1 << c), ok) if v >= 1 << c
                       else ("digit", g, v, ok))
        elif phase in ("wait", "copy") or (phase == "saved" and t < h + 2 * high):
            pos = t - 2 * (n - groups[g][1]) if phase == "wait" else t - 2 * high
            assert pos == z
            wire = ("V", pos)
            if phase == "copy":
                v = v * 2 + table[pos]
                tag = (("saved", 0, v - (1 << size), ok) if v >= 1 << size
                       else ("copy", 0, v, ok))
        else:
            bit = (h + 2 * n - t - 1) // 2
            if phase == "saved":
                wire = ("i", bit)
                pick = i >> bit & 1
                half = 1 << bit
                tag = ("last", pick, (v >> (half * (1 - pick))) & ((1 << half) - 1), ok)
            else:
                assert phase == "last"
                wire = ("x", bit)
                tag = ("saved", 0, v, ok & ((x >> bit & 1) == g))
        now = wire[0] == "V"
        if now:
            z += 1
        else:
            assert wire not in seen and 0 <= wire[1] < n
            seen.add(wire)
        intervals += now and not last
        last = now
    assert len(seen) == 2 * n and z == h and 1 <= intervals <= k
    assert tag[0] == "saved" and tag[2] in (0, 1)
    assert (tag[2] & tag[3]) == ((x == i) & table[i])


def main():
    rng = Random(174)
    cover_controls(rng)
    total = 0
    for n in range(1, 4):
        h = 1 << n
        for k in range(1, n + 1):
            labels = [set() for _ in range(h + 2 * n)]
            for table in product(range(2), repeat=h):
                for x, i in product(range(h), repeat=2):
                    scan(n, k, x, i, table, labels)
                    total += 1
            _, size, groups = layout(n, k)
            assert max(map(len, labels)) <= 8 * sum(1 << c for c, _ in groups) + 8 * (1 << size)
    print("all small scans", total)
    samples = 0
    for n in [4, 5, 6, 8, 12, 16]:
        h = 1 << n
        table = [rng.randrange(2) for _ in range(h)]
        for k in range(1, n + 1):
            i = rng.randrange(h)
            for x, idx in [(0, 0), (h - 1, h - 1), (i, i), (i ^ 1, i)]:
                scan(n, k, x, idx, table, None)
                samples += 1
    print("longer scans", samples)


if __name__ == "__main__":
    main()
