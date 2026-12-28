"""Ordinary singleton votes and paired controls. Run with Python 3, no packages."""

from collections import Counter


def connect(g, v, w):
    assert v != w and w not in g[v]
    g[v].add(w)
    g[w].add(v)


def path(n):
    g = [set() for _ in range(n)]
    for i in range(n - 1):
        connect(g, i, i + 1)
    return g


def ring(arms):
    """Cycle, numbering each position immediately followed by its pendant path."""
    g, sites = [], []
    for length in arms:
        sites.append(len(g))
        for j in range(length + 1):
            g.append(set())
            if j:
                connect(g, len(g) - 2, len(g) - 1)
    for i, v in enumerate(sites):
        connect(g, sites[i - 1], v)
    return g


def union(*parts):
    g = []
    for part in parts:
        offset = len(g)
        g.extend({offset + x for x in ns} for ns in part)
    return g


def layers(g, root):
    seen, last = {root}, {root}
    for _ in range(4):
        last = set().union(*(g[x] for x in last)) - seen
        seen.update(last)
        yield last


def votes(g, r):
    _, b, c, d = layers(g, r)
    spare = {x for x in c if g[x] - b}
    return (bool(spare) and any(spare <= g[x] for x in b),
            any(g[x] & c for x in c),
            any(c <= g[x] for x in d),
            any(g[x] <= c for x in d))


def ordinary(g, r, tables):
    """Full unrestricted two-name recursion, using a shared codebook per comparison."""
    types = [int(x == r) for x in range(len(g))]
    supports = []
    for book in tables:
        pop = Counter(types)
        new = []
        for x, ns in enumerate(g):
            close = Counter(types[y] for y in ns)
            missing = frozenset(k for k in pop if pop[k] > close[k] + (types[x] == k))
            key = types[x], frozenset(close), missing
            new.append(book.setdefault(key, len(book)))
        types = new
        supports.append(frozenset(types))
    return supports


def rows(g, r):
    a, b, c, _ = layers(g, r)
    active = {x for x in a if len(g[x]) > 1}
    forward = {x for x in b if g[x] - a}
    u = {x for x in forward if active <= g[x]}
    p = forward - u
    return {tuple((bool(g[x] & j), bool(j - g[x])) for j in (u, p))
            + (bool(g[x] - b),) for x in c}


def compare_balls(g, h, r, depth, project):
    # Compare induced balls, aligning by projection and true degree.
    def record(graph):
        ball = {r}
        for _ in range(depth):
            ball.update(set().union(*(graph[x] for x in ball)))
        assert len({project(x) for x in ball}) == len(ball)
        return {project(x): (len(graph[x]), {project(y) for y in graph[x] & ball})
                for x in ball}
    assert record(g) == record(h)


# Label, cycle arms, vote index, expected totals on the two bare graphs.
CASES = (
    ("six", [2, 2, 1, 3, 1, 2], 0, (12, 10)),
    ("seven", [0] * 7, 1, (14, 0)),
    ("eight-cover", [0] * 4 + [1] + [0] * 3, 2, (12, 0)),
    ("eight-full", [5] + [0] * 7, 3, (16, 2)),
)


def compare(arms, j, target, cap=None, isolates=0):
    base = ring(arms)
    n = len(base)
    g, h = union(base, base), ring(2 * arms)
    if cap is not None:
        # Include at least cap copies of both possible varying components.
        pad = union(*([base, h] * cap + [path(1)] * isolates))
        good = (path(8), ring([0] * 7), ring([0] * 8), ring([0] * 8))[j]
        assert all(votes(good, x)[j] for x in range(len(good)))
        surplus = 2 * (target[0] + sum(votes(pad, x)[j] for x in range(len(pad)))) - 2*n - len(pad)
        while surplus < 2 or 2*n + len(pad) - isolates < 47:
            pad = union(pad, good)
            surplus += len(good)
        threes = surplus % 2
        twos = (surplus - 3 * threes) // 2
        pad = union(pad, *([path(3)] * threes + [path(2)] * twos))
        g, h = union(g, pad), union(h, pad)
        assert all(sum(not ns for ns in a) == isolates for a in (g, h))

    def project(x):
        return x % n if x < 2*n else x

    scores = [0, 0]
    changes, differences = [], []
    for r in range(len(g)):
        images = {project(y) for y in g[r]}
        assert images == {project(y) for y in h[r]}
        assert len(images) == len(g[r]) == len(h[r]) <= 3
        compare_balls(g, h, r, 3 if len(arms) == 8 else 2, project)
        assert rows(g, r) == rows(h, r)
        books = [{} for _ in range(4)]
        t, u = (ordinary(a, r, books) for a in (g, h))
        assert t[:3] == u[:3]
        pair = [votes(a, r)[j] for a in (g, h)]
        for i in (0, 1):
            scores[i] += pair[i]
        if t[3] != u[3]:
            differences.append(r)
        if pair[0] != pair[1]:
            assert pair == [True, False] and t[3] != u[3]
            changes.append(r)
    assert changes[0] == 0 and max(changes) < 2*n
    if cap is None:
        assert tuple(scores) == target
    else:
        assert 2 * scores[0] == len(g) and scores[0] - scores[1] == target[0] - target[1]
    return len(g), scores, changes, len(differences)


def main():
    total = 0
    for name, arms, j, target in CASES:
        plain = compare(arms, j, target)
        total += plain[0]
        print(name, "order, scores, changed roots, rank-five differences", plain)
        for i in (0, 1, 2, 3, 8):
            padded = compare(arms, j, target, 2, i)
            total += padded[0]
            assert padded[2] == plain[2]
            print(" isolates", i, "order", padded[0], "scores", *padded[1])
    print("paired roots", total)


if __name__ == "__main__":
    main()
