"""Supervisor checks for the raw product ports and the component criterion.

Run with python3 -B from the repository root. No third-party packages.
"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from runpy import run_path
from subprocess import check_output

PIN = "410de1ec66438bdaa7aee8272edc8a611e67811c"
TICKETS = Path("programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets")


def pinned(name):
    path = TICKETS / name
    assert path.read_bytes() == check_output(["git", "show", PIN + ":" + str(path)])
    return run_path(str(path))


def local():
    source = pinned("lift-products/ports.py")
    pairs = list(product(range(8), repeat=2))
    for c in (0, 1):
        match = {}
        passing = {(x, y) for x, y in pairs if (x & y).bit_count() % 2 == c}
        for w in range(8):
            if w.bit_count() % 2 == c:
                continue
            for s in range(8):
                if w & s:
                    continue
                # A reversed port means neither local test succeeds.
                p = (w, s)
                def left(x):
                    return x & (w | s) == w
                def right(y):
                    return y & (7 ^ s) == w
                for a in range(8):
                    assert left(a) == source["left"](a, p)
                    assert right(a) == source["right"](a, p)
                rows = {(x, y) for x, y in pairs if not left(x) and not right(y)}
                if rows:
                    match[p] = rows
        total = 0
        for rows in match.values():
            for e in range(3):
                def shared(cells):
                    return {((x >> e) & 1, (y >> e) & 1) for x, y in cells}
                assert shared(rows) == shared(rows & passing)
                total += len(shared(rows))
        counts = Counter()
        for r in (1, 2, 3):
            for ports in combinations(match, r):
                common = set.intersection(*(match[p] for p in ports))
                if common:
                    counts[r] += 1
                    if r <= 2:
                        assert common & passing
                    elif not common & passing:
                        counts["forced"] += 1
        if c:
            hard_stop = match[0, 1] & match[0, 6] & match[3, 0]
            assert hard_stop == {(5, 5), (5, 7)}
            assert {x & y for x, y in hard_stop} == {5}
        print("charge", c, "per shared position", total // 3, dict(counts))


def components(n, edges):
    adj = [set() for _ in range(n)]
    for i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    remaining = set(range(n))
    parts = []
    while remaining:
        start = remaining.pop()
        piece = {start}
        stack = [start]
        while stack:
            x = stack.pop()
            fresh = remaining & adj[x]
            stack.extend(fresh)
            piece.update(fresh)
            remaining.difference_update(fresh)
        parts.append(piece)
    return sorted(parts, key=len, reverse=True)


def boundaries(edges):
    # Independent check by forming the actual set of boundaries.
    out = {0}
    for a, b in edges:
        out |= {z ^ (1 << a) ^ (1 << b) for z in out}
    return out


def graph():
    cubic = pinned("lift-width/checks.py")["cubic"]
    for q in (1, 3, 4):
        n = 8 * q * q
        edges = cubic(q)
        for u, v in combinations(range(n), 2):
            rest = [(a, b) for a, b in edges if not {u, v} & {a, b}]
            assert len(components(n, rest)[0]) == n - 2
        print("pair removals", q, n * (n - 1) // 2)
    edges = cubic(1)
    counts = Counter()
    for size in range(3, 6):
        for deleted in combinations(edges, size):
            rest = set(edges) - set(deleted)
            parts = components(8, rest)
            if len(parts) == 1 or len(parts[0]) <= 4:
                continue
            counts["disconnected"] += 1
            small = [sum(1 << i for i in part) for part in parts[1:]]
            root = 1 << min(parts[0])
            possible = boundaries(rest)
            for fixed in boundaries(deleted):
                for charge in range(1 << 8):
                    if charge.bit_count() % 2 == 0:
                        continue
                    residual = charge ^ fixed
                    good = all((residual & part).bit_count() % 2 == 0 for part in small)
                    assert good == ((residual ^ root) in possible)
                    counts["compatible" if good else "obstructed"] += 1
    assert counts["compatible"] and counts["obstructed"]
    print("boundary cases", dict(counts))


if __name__ == "__main__":
    assert __debug__
    local()
    graph()
