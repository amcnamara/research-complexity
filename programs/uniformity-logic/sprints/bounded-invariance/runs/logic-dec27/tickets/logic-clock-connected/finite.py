"""Enumerate the partial movements and signs on at most five labelled cells."""
from collections import Counter
from itertools import product


def axes(n):
    # Missing steps stay. An actual self-step is never an option.
    allowed = {(-1, -1), (-1, 0), (0, 1), (1, 1)}
    signs = list(product((-1, 0, 1), repeat=n))
    for f in product(range(n), repeat=n):
        edges = [(x, y) for x, y in enumerate(f) if x != y]
        if len({y for _, y in edges}) != len(edges):
            continue
        b = list(range(n))
        for x, y in edges:
            b[y] = x
        b = tuple(b)
        valid = {s for s in signs if all((s[x], s[y]) in allowed for x, y in edges)
                 and all((x != f[x] or s[x] >= 0) and (x != b[x] or s[x] <= 0)
                         for x in range(n))}
        yield (f, b), valid, {tuple(-t for t in s) for s in valid}


def connected(steps, n):
    seen, pending = {0}, [0]
    while pending:
        x = pending.pop()
        for f in steps:
            if f[x] not in seen:
                seen.add(f[x])
                pending.append(f[x])
    return len(seen) == n


def coords(steps, n):
    r, l, u, d = steps
    z, = [x for x in range(n) if x == l[x] == d[x]]
    cells = {}
    start = z
    for j in range(n):
        here = start
        for i in range(n):
            cells[i, j] = here
            if r[here] == here:
                break
            here = r[here]
        if start == u[start]:
            break
        start = u[start]
    assert len(cells) == (i+1)**2 == n and i == j
    assert set(cells.values()) == set(range(n))
    for (x, y), v in cells.items():
        for f, (dx, dy) in zip(steps, ((1, 0), (-1, 0), (0, 1), (0, -1))):
            assert f[v] == cells.get((x+dx, y+dy), v)
    return cells


def boards(n):
    axes_n = list(axes(n))
    stats = Counter()
    stats["pairs"] = len(axes_n)**2
    for h, plus, _ in axes_n:
        for v, _, minus in axes_n:
            if not all(a[b[x]] == b[a[x]] for a in h for b in v for x in range(n)):
                continue
            steps = h + v
            if not connected(steps, n):
                continue
            stats["connected commuting"] += 1
            for s in plus & minus:
                if 0 not in s:
                    assert all(x != f[x] for x in range(n) for f in steps)
                    stats["without zero"] += 1
                else:
                    cells = coords(steps, n)
                    assert all(s[t] == (x > y)-(x < y) for (x, y), t in cells.items())
                    stats["with zero"] += 1
    print(n, dict(stats))
    return stats


def closed_rows(limit):
    # All possible positive row totals up to the largest tested length.
    # Eliminate vertices with no possible successor. Any cycle would survive.
    live = set(range(1, 6*limit+1))
    while live:
        keep = {x for x in live if 2*x in live or (x % 3 == 0 and x//3 in live)}
        assert keep < live
        live = keep


if __name__ == "__main__":
    closed_rows(5)
    total = Counter()
    for i in range(1, 6):
        total.update(boards(i))
    assert total["with zero"] == 1 + 24
    print(dict(total))
