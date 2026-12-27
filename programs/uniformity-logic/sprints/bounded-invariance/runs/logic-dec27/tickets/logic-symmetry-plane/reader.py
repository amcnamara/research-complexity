"""Recover all possible starts using adjacency only, then audit the result."""
from dataclasses import dataclass
from functools import cache

from cubes import bp, clock, cost, layers, need, one, piece, trials, union


@dataclass
class Cell:
    x: int
    y: int
    label: int
    tips: dict
    sites: dict
    points: set
    votes: set


def reader(g, q):
    # Use the pinned radius-6 site/arm tests, with a new unit and start test.
    k = q+5
    root, advance, near, ports = bp.layer_tests(g, q)

    def cross(hub, code):
        prev, s = hub, ports(hub)[code]
        for _ in range(4*k):
            prev, s = s, advance(prev, s)
        return s

    @cache
    def owner(hub):
        table = set(ports(hub))
        if table == {1, 2, 3}:
            return hub
        j = one(table-{4, 5})
        need(6 <= j <= k and table == {4, 5, j})
        return cross(hub, j)

    @cache
    def weak(x):
        need(set(ports(x)) == {1, 2, 3})
        y = cross(x, 1)
        j = one(set(ports(y))-{4, 5})
        need(x != y and 6 <= j <= k and set(ports(y)) == {4, 5, j})
        points, votes = {x, y}, {x}
        tips, sites = {}, {}
        for hub in (x, y):
            for code, first in ports(hub).items():
                prev, p = hub, first
                for i in range(1, k+1):
                    r = advance(prev, p)
                    after = advance(p, r)
                    need(p != r and points.isdisjoint({p, r}))
                    points.update((p, r))
                    votes.add(p)
                    last, z = p, root(p)
                    for b in range(1+(i == code)):
                        found, front, last, z = piece(g, last, z)
                        need(points.isdisjoint(found))
                        points.update(found)
                        if b == 0:
                            votes.update(found if i == code else front)
                    need(z == r and last == root(r))
                    sites[p] = hub, 2*i-1
                    sites[r] = hub, 2*i
                    prev, p = r, after
                tips[code] = prev, p
        need(tips[1] == tips[j][::-1])
        return Cell(x, y, j-6, tips, sites, points, votes)

    @cache
    def checked(x):
        c = weak(x)
        jumps = {}
        for code, back in ((2, 4), (3, 5), (4, 2), (5, 3)):
            prev, s = c.tips[code]
            for _ in range(2*k):
                prev, s = s, advance(prev, s)
            other = weak(owner(s))
            need(s == (other.x if back < 4 else other.y))
            need(other.tips[back] == c.tips[code][::-1])
            need(x == other.x or c.points.isdisjoint(other.points))
            jumps[code] = other.x
        return tuple(jumps[d] for d in (2, 4, 3, 5))

    def possible(f):
        # Every hub has three neighbors continuing from it through layer six.
        # This redundant filter avoids long trials at most nonhubs.
        _, _, reach = layers(g, f, 6)
        if all(reach[u] == 6 for u in g[f]):
            yield f
        for site in trials(g, f):
            try:
                yield owner(near(site))
            except (KeyError, ValueError):
                continue

    return possible, weak, checked


def audit(g, q, weak, checked, hits):
    dead = {x for x, row in enumerate(g) if any(
        x != y and len(row & g[y]) >= 2 for y in union(g, row))}
    seen, paid = set(), {}
    for x in range(len(g)):
        # The filter is necessary at every checked hub in these examples.
        _, _, reach = layers(g, x, 6)
        if any(reach[u] < 6 for u in g[x]):
            continue
        try:
            checked(x)
        except (ValueError, KeyError):
            continue
        c = weak(x)
        assert seen.isdisjoint(c.points) and len(c.points) == cost(q) == 2*len(c.votes)
        assert c.points-dead == c.sites.keys() | {x, c.y}
        assert all(len(g[y]-dead) == 2 for y in c.sites)
        assert not (dead & (g[x] | g[c.y]))
        seen.update(c.points)
        paid.update({u: x for u in c.votes})
    assert hits.items() <= paid.items() and 2*len(hits) <= len(seen) <= len(g)
    if len(g) == 2*len(hits):
        assert len(g) == cost(q)*len(set(hits.values())) and bp.parts(g) is not None


def evaluate(g, q, alphabet=None, rule=None):
    assert bp.cubic(g)
    possible, weak, checked = reader(g, q)

    def label(x):
        return alphabet[weak(x).label]

    def parity(x):
        a = label(x)
        return a.x, a.y

    @cache
    def moves(x):
        return clock.recover(x, checked(x), parity)

    def flags(x):
        from dataclasses import replace
        left, _, down, _ = moves(x)
        return replace(label(x), x=left is None, y=down is None)

    @cache
    def good(x):
        from dataclasses import replace
        for y in checked(x):
            for z in checked(y):
                for w in checked(z):
                    checked(w)
        if rule is not None:
            clock.check_geometry(x, moves)
            l, r, d, u = moves(x)
            c = flags(x)
            rule(c, flags(l) if l is not None else c,
                 flags(r) if r is not None else replace(c, x=True),
                 flags(d) if d is not None else c,
                 flags(u) if u is not None else replace(c, y=True))
        return weak(x).votes

    hits = {}
    for f in range(len(g)):
        for x in possible(f):
            try:
                if f in good(x):
                    hits[f] = x
                    break
            except (ValueError, KeyError):
                continue
    audit(g, q, weak, checked, hits)
    return hits


if __name__ == "__main__":
    from drawing import make
    for w in (1, 2, 3, 4):
        g, _, cells = make(w, w, 2, [i % 2 for i in range(w*w)])
        hits = evaluate(g, 2)
        assert hits == {u: c.x for c in cells for u in c.votes}
        print("side", w, "vertices", len(g), "true", len(hits))
