"""Pointed graph controls for the distance tests, votes and padding.
Indices are shuffled actual labels. The graph is uncoloured and loopless.
"""
from functools import cache
from itertools import combinations
from random import Random

from stars import anchor, lengths


def link(g, x, y):
    assert x != y
    g[x].add(y)
    g[y].add(x)


def generate(q, r, m, pad, missing_rows=False):
    """Two incidence orders (second reversed) and complete private stars."""
    rng = Random(73)
    ds = lengths(q, r, pad is not None)
    sizes = [0 if missing_rows and 0 < i < q else m for i in range(3*q)]
    if pad is not None:
        sizes.append(pad)
    n = 1 + sum(ds) + sum(sizes)
    labels = list(range(n))
    rng.shuffle(labels)
    g = [set() for _ in labels]
    center = labels.pop()
    arms = tuple(tuple(labels.pop() for _ in range(d)) for d in ds)
    for path in arms:
        for x, y in zip((center,) + path[:-1], path, strict=True):
            link(g, x, y)
    roles = [tuple(labels.pop() for _ in range(h)) for h in sizes]
    assert not labels
    for role, path in zip(roles, arms):
        for x in role:
            link(g, x, path[0])
    for x in roles[0]:
        for path in arms[len(roles):-3]:
            if rng.randrange(2):
                link(g, x, path[0])
    for i in range(3*q):
        if i % q and roles[i]:
            for x, y in zip(roles[i-i%q], roles[i], strict=True):
                link(g, x, y)
    for i, x in enumerate(roles[0]):
        for j in range(m):
            for h, pos in [(q, i), (2*q, m-1-i)]:
                if (i == j if missing_rows else pos >= j):
                    link(g, x, roles[h][j])
    if pad is not None:
        for x, y in combinations(roles[-1], 2):
            if rng.randrange(2):
                link(g, x, y)
    return g, (center, arms, tuple(map(frozenset, roles)))


def layers(g, x, bound):
    levels = [{x}]
    seen = {x}
    for _ in range(bound):
        layer = {y for z in levels[-1] for y in g[z]} - seen
        seen.update(layer)
        levels.append(layer)
    return levels


def parses(g, q, r, padded):
    ds = lengths(q, r, padded)
    guide = ds[-2]
    role_count = 3*q + int(padded)
    universe = set(range(len(g)))

    @cache
    def parse_center(center):
        levels = layers(g, center, guide+2)
        fixed = {center}
        arms = []
        for d in ds:
            tips = {x for x in levels[d] if not g[x] & levels[d+1]}
            path = []
            for i in range(d, 0, -1):
                if len(tips) != 1 or tips & fixed:
                    return None
                x, = tips
                path.append(x)
                fixed.add(x)
                tips = g[x] & levels[i-1]
            arms.append(tuple(reversed(path)))
        data = universe - fixed
        if not data <= levels[2]:
            return None
        roles = tuple(frozenset(g[path[0]] & data) for path in arms[:role_count])
        if not all(roles[i] for i in (0, q, 2*q)):
            return None
        if sum(map(len, roles)) != len(data) or set().union(*roles) != data:
            return None
        if g[center] != {path[0] for path in arms}:
            return None
        for i, path in enumerate(arms):
            for j, x in enumerate(path):
                need = {path[j-1] if j else center}
                if j+1 < len(path):
                    need.add(path[j+1])
                allow = set()
                if j == 0 and i < role_count:
                    need |= roles[i]
                if j == 0 and role_count <= i < role_count+r:
                    allow = roles[0]
                if not need <= g[x] <= need | allow:
                    return None
        for i, role in enumerate(roles):
            if i == 3*q:
                allowed = role
            elif i % q:
                allowed = roles[i-i%q]
            else:
                allowed = set().union(*roles[i+1:i+q])
                allowed |= (roles[q] | roles[2*q]) if i == 0 else roles[0]
            if any(not (g[x] & data) <= allowed for x in role):
                return None
        return center, tuple(arms), roles

    @cache
    def parse_tip(f):
        levels = layers(g, f, guide+1)
        group = levels[-1] if len(levels[-1]) == 1 else levels[-2]
        return parse_center(next(iter(group))) if len(group) == 1 else None

    for pin in range(len(g)):
        levels = layers(g, pin, 2*guide+1)
        last = next(s for s in reversed(levels) if s)
        if len(last) != 1 or set().union(*levels) != universe:
            yield None
        else:
            yield parse_tip(next(iter(last)))


def primary(g, roles, q, x):
    """Incidence checks only. Source condition is identically true."""
    a = roles[0]
    for y in (roles[q], roles[2*q]):
        if any(not (g[i] & y) for i in a) or any(not (g[j] & a) for j in y):
            return False
        if x in a:
            for i in a - {x}:
                one, two = g[x] & y, g[i] & y
                if not (one < two or two < one):
                    return False
        if x in y and any(g[x] & a == g[j] & a for j in y - {x}):
            return False
    return True


def count(g, q, r, p, padded, expected):
    hits = 0
    for pin, parse in enumerate(parses(g, q, r, padded)):
        assert parse == expected
        if parse is None:
            continue
        center, arms, roles = parse
        slots = [center] + [x for path in arms for x in path]
        if pin in slots:
            hits += not padded and slots.index(pin) < p*len(slots)//q
        for i, role in enumerate(roles[:3*q]):
            if pin in role and (padded or i % q < p):
                x = anchor(g, roles[i-i%q:i-i%q+q], pin)
                hits += x is not None and primary(g, roles, q, x)
    return hits


def exercise():
    flips = pins = 0
    for q, r, p, m, pad in [(2, 0, 1, 1, None), (3, 1, 1, 2, None),
                            (4, 2, 2, 3, None), (3, 1, 1, 3, 5)]:
        g, layout = generate(q, r, m, pad)
        center, arms, roles = layout
        padded = pad is not None
        b = count(g, q, r, p, padded, layout)
        assert b == (3*m*q if padded else p*len(g)//q)
        pins += len(g)
        # Duplicates carry precisely the old neighborhood.
        for x in [center, arms[-1][-1], arms[1][1]] + [min(u) for u in roles if u]:
            h = list(map(set, g)) + [set()]
            for y in g[x]:
                link(h, y, len(g))
            target = None
            for i, role in enumerate(roles):
                if x in role:
                    ext = list(roles)
                    ext[i] = role | {len(g)}
                    target = (center, arms, tuple(ext))
            v = count(h, q, r, p, padded, target)
            if padded:
                assert (v == b if x in roles[-1] else v < b)
            else:
                assert q*v < p*len(h)
            pins += len(h)
        if q != 2:
            continue
        free = set()
        for i, j in [(0, q), (0, 2*q), (0, 1), (q, q+1), (2*q, 2*q+1)]:
            free.add(frozenset(roles[i] | roles[j]))
        for x, y in combinations(range(len(g)), 2):
            h = list(map(set, g))
            h[x] ^= {y}
            h[y] ^= {x}
            target = layout if frozenset((x, y)) in free else None
            assert 2*count(h, q, r, p, padded, target) < len(h)
            flips += 1
            pins += len(h)
    # Column stars alone pass, the uncovered rows can carry any bits.
    q, r, m = 3, 2, 3
    g, layout = generate(q, r, m, 5, missing_rows=True)
    assert count(g, q, r, 1, True, layout) == 2*q*m
    print("layout and vote checks", pins+len(g), "single flips", flips)


if __name__ == "__main__":
    exercise()
