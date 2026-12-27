"""Exercises of the simple-graph shape. All graph tables are undirected and loopless."""
from collections import Counter
from dataclasses import dataclass
from itertools import combinations
from math import comb
from random import Random


@dataclass
class Layout:
    isolate: int
    hub: int
    arms: tuple  # every arm in order of length, listing vertices outward
    sorts: tuple  # three sets A, B, C


def link(g, x, y):
    assert x != y
    g[x].add(y)
    g[y].add(x)


def generate(m, flags, mask, seed=17):
    """Independent construction, with shuffled labels. First 2*m*m bits give AB,AC."""
    lengths = range(3, 8+flags)
    n = 2 + sum(lengths) + 3*m
    labels = list(range(n))
    Random(seed).shuffle(labels)
    g = [set() for _ in labels]
    iso, hub = labels.pop(), labels.pop()
    arms = []
    for d in lengths:
        path = tuple(labels.pop() for _ in range(d))
        arms.append(path)
        for a, b in zip((hub,) + path[:-1], path, strict=True):
            link(g, a, b)
    a, b, c = data = [tuple(labels.pop() for _ in range(m)) for _ in range(3)]
    assert not labels
    for group, path in zip(data, arms[:3], strict=True):
        for x in group:
            link(g, x, path[0])
    for y in b+c+tuple(arm[0] for arm in arms[3:-2]):
        for x in a:
            if mask & 1:
                link(g, x, y)
            mask >>= 1
    assert not mask
    return g, Layout(iso, hub, tuple(arms), tuple(map(set, data)))


def layers(g, start, bound):
    """The bounded unary expansion, layer zero included."""
    levels = [{start}]
    used = {start}
    for _ in range(bound):
        new = set().union(*(g[x] for x in levels[-1])) - used
        levels.append(new)
        used.update(new)
        if not new:
            break
    levels.extend(set() for _ in range(bound+1-len(levels)))
    return levels


def parse(g, pin, flags):
    """Follow the distance and singleton tests. No labels are singled out a priori."""
    L = 6+flags
    iso = {x for x in range(len(g)) if not g[x]}
    if len(iso) != 1 or pin in iso:
        return None
    core = set(range(len(g))) - iso
    levels = layers(g, pin, 2*L+1)
    if core != set().union(*levels):
        return None
    end = next(layer for layer in reversed(levels) if layer)
    if len(end) != 1:
        return None
    f, = end
    levels = layers(g, f, L+1)
    radius = L+1 if len(levels[L+1]) == 1 else L
    if len(levels[radius]) != 1:
        return None
    hub, = levels[radius]
    levels = layers(g, hub, L+2)
    arms = []
    fixed = {hub}
    for d in range(3, L+2):
        group = {x for x in levels[d] if not g[x] & levels[d+1]}
        path = []
        for i in range(d, 0, -1):
            if len(group) != 1 or group & fixed:
                return None
            x, = group
            fixed.add(x)
            path.append(x)
            group = g[x] & levels[i-1]
        arms.append(tuple(reversed(path)))
    data = core - fixed
    if not data <= levels[2]:
        return None
    sides = tuple(data & g[path[0]] for path in arms[:3])
    if not all(sides) or data != set().union(*sides):
        return None
    if any(a & b for a, b in combinations(sides, 2)):
        return None
    A, B, C = sides
    if g[hub] != {arm[0] for arm in arms}:
        return None
    for j, arm in enumerate(arms):
        for i, x in enumerate(arm):
            need = {arm[i-1] if i else hub}
            if i+1 < len(arm):
                need.add(arm[i+1])
            optional = set()
            if i == 0:
                if j < 3:
                    need |= sides[j]
                elif j < len(arms)-2:
                    optional = A
            if not need <= g[x] <= need | optional:
                return None
    for side in (A, B | C):
        if any(g[x] & side for x in side):
            return None
    return Layout(next(iter(iso)), hub, tuple(arms), sides)


def all_pins(g, flags, expected):
    for p in range(len(g)):
        assert parse(g, p, flags) == (expected if g[p] else None), p


def valid():
    count = 0
    for m, flags in [(1, 0), (2, 1), (1, 4)]:
        for mask in range(1 << (2*m*m+flags*m)):
            g, expected = generate(m, flags, mask, mask+1)
            all_pins(g, flags, expected)
            count += len(g)
    print("prescribed layouts, all starts", count)


def damaged():
    # Two full rank orders, with opposite orientations on the two rows.
    g, sh = generate(2, 1, 0b10_0111_1011)
    stats = Counter()
    for i, j in combinations(range(len(g)), 2):
        h = list(map(set, g))
        h[i] ^= {j}
        h[j] ^= {i}
        if sum(not nbrs for nbrs in h) != 1:
            key = "outside guard"
        else:
            a, b, c = sh.sorts
            free = (b | c) | {sh.arms[3][0]}
            if (i in a and j in free) or (j in a and i in free):
                key = "free"
            else:
                key = "malformed"
        all_pins(h, 1, sh if key == "free" else None)
        stats[key] += 1

    for x in range(len(g)):
        h = list(map(set, g)) + [set()]
        for z in g[x]:
            link(h, z, len(g))
        target = None
        for side in sh.sorts:
            if x in side:
                target = Layout(sh.isolate, sh.hub, sh.arms,
                                tuple(s | {len(g)} if x in s else s for s in sh.sorts))
                assert h[x] == h[-1]  # detected at the incidence stage
        all_pins(h, 1, target)
        stats["data twin" if target else "other duplicate"] += 1
    print("mutated layouts", dict(sorted(stats.items())))


def guard():
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        count = 0
        for word in range(1 << len(pairs)):
            nonempty = set()
            for i, edge in enumerate(pairs):
                if (word >> i) & 1:
                    nonempty.update(edge)
            count += bool(nonempty) and len(nonempty) == n-1
        baseline = n*sum((-1)**i * comb(n-1, i) * (1 << comb(n-1-i, 2))
                         for i in range(n)) if n > 1 else 0
        assert count == baseline
        print("guard", n, count)


if __name__ == "__main__":
    guard()
    valid()
    damaged()
