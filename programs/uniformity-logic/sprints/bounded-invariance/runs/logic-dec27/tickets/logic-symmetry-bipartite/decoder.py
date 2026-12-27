"""Exercise the two-name checks on an uncolored adjacency table."""
from dataclasses import dataclass
from functools import cache
from itertools import permutations, product

from blocks import (cost, cubic, detour, layer_tests, make, need, one, parts,
                    recoveries, union, voters)


@dataclass
class Cell:
    x: int
    y: int
    label: int
    tips: dict
    sites: dict
    points: set
    votes: set


def uniform(c, left, right, down, up):
    need(c == left == right == down == up)


def reader(g, q, rule=uniform):
    # The implemented rule is commutation together with an arbitrary
    # predicate of five letters. No part or intended role is supplied.
    k = q+5
    root, advance, near, ports = layer_tests(g, q)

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
                    groups = detour(g, p, root(p), r, 1+(i == code))
                    need(groups[-2] == {root(r)})
                    for part in groups:
                        need(points.isdisjoint(part))
                        points.update(part)
                    votes.update(voters(groups))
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
            need(s == (other.x if back <= 3 else other.y))
            need(other.tips[back] == c.tips[code][::-1])
            need(x == other.x or c.points.isdisjoint(other.points))
            jumps[code] = other.x
        return jumps

    @cache
    def good(x):
        step = checked(x)
        for u in step.values():
            checked(u)
        hv = checked(step[2])[3]
        vh = checked(step[3])[2]
        need(hv == vh)
        checked(hv)
        rule(weak(x).label, *(weak(step[i]).label for i in (4, 2, 5, 3)))
        return weak(x).votes

    def read(f):
        try:
            if f in good(f):
                return f
        except (KeyError, ValueError):
            pass
        for _, s in recoveries(g, f):
            try:
                x = owner(near(s))
                if f in good(x):
                    return x
            except (KeyError, ValueError):
                pass
        return None

    return read, weak, checked


def four_cycles(g):
    # External diagnostic only. A pair of distinct common neighbors
    # witnesses a quadrilateral through x and y.
    return {x for x, row in enumerate(g)
            if any(x != y and len(row & g[y]) >= 2 for y in union(g, row))}


def audit(g, q, weak, checked, hits):
    # Check every possible X, including those whose rule failed.
    deleted = four_cycles(g)
    seen = set()
    eligible = {}
    for x in range(len(g)):
        try:
            checked(x)
        except (KeyError, ValueError):
            continue
        cell = weak(x)
        assert len(cell.points) == 2*len(cell.votes) == cost(q)
        assert seen.isdisjoint(cell.points)
        seen.update(cell.points)
        eligible.update({y: x for y in cell.votes})
        live = cell.points-deleted
        assert live == cell.sites.keys() | {x, cell.y}
        assert all(not (g[u] & deleted) for u in (x, cell.y))
        assert all(len(g[u]-deleted) == 2 for u in cell.sites)
        for hub in (x, cell.y):
            front, visited = {hub}, {hub}
            for i in range(1, 2*(q+5)+1):
                front = union(g, front)-deleted-visited
                visited.update(front)
                assert len(front) == 3
                assert all(cell.sites[u] == (hub, i) for u in front)
    assert hits.items() <= eligible.items()
    assert 2*len(hits) <= len(seen) <= len(g)
    if 2*len(hits) == len(g):
        assert hits == eligible and len(g) == cost(q)*len(set(hits.values()))
        assert parts(g) is not None


def all_starts(g, q, rule=uniform):
    assert cubic(g)
    read, weak, checked = reader(g, q, rule)
    hits = {f: r for f in range(len(g)) if (r := read(f)) is not None}
    audit(g, q, weak, checked, hits)
    return hits


def examples():
    total = graphs = successes = 0
    for n in (1, 2, 3):
        perms = list(permutations(range(n)))
        letters = list(product(range(2), repeat=n)) if n < 3 else [(0,)*n, (1, 0, 0)]
        for h, v, word in product(perms, perms, letters):
            g, cells = make(2, word, h, v, 702+graphs)
            hits = all_starts(g, 2)
            target = {u: c.x for j, c in enumerate(cells)
                      if h[v[j]] == v[h[j]]
                      and all(word[j] == word[t] for t in (h[j], v[j], h.index(j), v.index(j)))
                      for u in c.eligible}
            assert target == hits
            successes += 2*len(hits) == len(g)
            total += len(g)
            graphs += 1
        print("through", n, "graphs", graphs, "balanced", successes, "starts", total)


if __name__ == "__main__":
    examples()
