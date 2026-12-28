"""One and two additional dissenters. A large region with no sensitive edge."""

from collections import Counter
from itertools import product
from packing import base_tree, grow
from pieces import full
from profiles import cycle, edge, histogram, profile, union, valid
from regions import CORE, pad, short, parts
from regular import petersen


def edges(g):
    return frozenset((x, y) for x, ns in enumerate(g) for y in ns if x < y)


def cycles_at(g, r):
    """Seven- and eight-cycles through one vertex."""
    out = set()

    def walk(path):
        x = path[-1]
        if len(path) >= 7 and r in g[x]:
            out.add(frozenset(tuple(sorted(pair)) for pair in zip(path, path[1:]+[r])))
        if len(path) < 8:
            for y in g[x]-set(path):
                walk(path+[y])

    walk([r])
    return out


def through(g, r):
    return frozenset().union(*cycles_at(g, r))


def keep(g, keep_edges):
    """Test the corresponding partial graph with the original degrees."""
    h = [set() for _ in g]
    for a, b in keep_edges:
        edge(h, a, b)
    return pad(h, [x for x in range(len(g)) for _ in range(len(g[x])-len(h[x]))])


def module():
    tree = base_tree()
    edge(tree, 10, 14)
    edge(tree, 12, 18)
    tree = grow(tree, [16, 20])
    g = pad(tree, [x for x in range(len(tree)) if len(tree[x]) == 1]+[12, 18])
    assert len(g) == 95
    return union(g, cycle(9))


def exchange(g, offset):
    a, b, c, d = [offset+v for v in (12, 18, 95, 96)]
    for x, y in [(a, b), (c, d)]:
        g[x].remove(y)
        g[y].remove(x)
    edge(g, a, c)
    edge(g, b, d)


def dissent(g):
    return {r for r in range(len(g)) if profile(g, r) in {'NP-GS', 'PQ-G', 'I'}}


def switches(count):
    extra = [] if count == 1 else [cycle(32)]
    fillers = 3 if count == 1 else 7
    h = union(*[module()]*count, *extra, *[petersen(17, 4)]*fillers, [set(), set()])
    assert valid(h)
    before = dissent(h)
    assert len(h) == 2*len(before)
    protected = frozenset().union(*(through(h, r) for r in before))
    expected = {104*i for i in range(count)}
    g = union(h)
    for r in expected:
        assert profile(h, r) == 'NPQ-GS'
        exchange(g, r)
        assert profile(g, r) == 'NP-GS'
    assert valid(g) and list(map(len, h)) == list(map(len, g))
    assert protected <= edges(g)
    assert dissent(g) == before | expected
    for r in range(len(g)):
        assert through(g, r) <= through(h, r)
    survivors = edges(g) & edges(h)
    partial = keep(h, survivors)
    assert valid(partial)
    assert all(profile(partial, x) == profile(g, x) for x in range(len(g)))
    books = [{}, {}, {}, {}]
    seen = {}
    for graph in h, g:
        for r in range(len(graph)):
            old = seen.setdefault(full(graph, r, books), profile(graph, r))
            assert old == profile(graph, r)
    print('order', len(g), 'negative', len(before), len(dissent(g)),
          'live scores', 2, 2-2*count)
    return 2*len(g)


def rows(m):
    """Horizontal rings, with alternating subdivided vertical edges."""
    g = union(*[cycle(2*m)]*m)
    for j in range(m):
        for i in range(j % 2, 2*m, 2):
            g.append(set())
            edge(g, 2*m*j+i, len(g)-1)
            edge(g, 2*m*((j+1) % m)+i, len(g)-1)
    return g


def local_choices(g, root):
    """Retain just a subset of cycle edges. Count distinct cycle unions."""
    seen = sorted(cycles_at(g, root), key=sorted)
    payloads = {frozenset().union(*(c for c, flag in zip(seen, bits) if flag))
                for bits in product((0, 1), repeat=len(seen))}
    result = Counter(profile(keep(g, payload), root) for payload in payloads)
    assert set(result) <= CORE
    return len(seen), result


if __name__ == '__main__':
    print('marks tested against full types', switches(1) + switches(2))
    for m in (6, 8, 12):
        g = rows(m)
        assert valid(g)
        assert short(g) == g and len(list(parts(g))) == 1
        assert set(histogram(g)) <= CORE
        print('rows', m, len(g), dict(histogram(g)))
        if m == 6:
            for r in (0, 1, 2*m*m):
                print('root', r, local_choices(g, r))
