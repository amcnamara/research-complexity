"""Fixed examples, residual counts and controls for short-cycle regions."""

from math import gcd

from packing import dist
from pieces import controls, pieces
from profiles import cycle, edge, histogram, layers, profile, theta, union, valid
from regular import cubic

CORE = set(pieces())
HARD = {'NP-GS', 'PQ-GS', 'Q-GS'}
TINY = {'q-G', 'Qp-G', 'N-GU', 'N-GV'}


def chain(g, count, links):
    h = union(*[g]*count)
    for i in range(count-1):
        for x, y in links:
            edge(h, len(g)*i+x, len(g)*(i+1)+y)
    return h


def short(g):
    # Subgraph consisting of the edges on cycles of lengths seven or eight.
    h = [set() for _ in g]
    for r in range(len(g)):
        a, b, c, d = layers(g, r)
        for x in c:
            if g[x] & c or any(len(g[y] & c) >= 2 for y in g[x] & d):
                v, = g[x] & b
                w, = g[v] & a
                if w not in h[r]:
                    edge(h, r, w)
    return h


def parts(g):
    rest = set(range(len(g)))
    while rest:
        todo = [rest.pop()]
        for u in todo:
            for v in g[u] & rest:
                todo.append(v)
                rest.remove(v)
        yield set(todo)


def pad(g, xs):
    """Raise the specified degrees with separate nine-cycle caps."""
    h = union(g, *[cycle(9) for _ in xs])
    for i, x in enumerate(xs):
        edge(h, x, len(g)+9*i)
    return h


def corrections():
    bases = pieces()
    _, a, b = controls()[-3:]
    cut = union(bases['NQ-GS'])
    cut[0].remove(1)
    cut[1].remove(0)
    extra = [pad(cycle(7), (0, 2)), pad(cycle(7), (0, 1, 3)),
             pad(cycle(8), (0, 1, 3)), cut, pad(bases['PQ-G'], (2, 7)),
             pad(a, (1, 8, 15))]
    all_pieces = list(bases.values()) + [g for _, g in cubic()] + extra
    clean = [g for g in all_pieces if set(histogram(g)) <= CORE]
    populations = list(map(histogram, clean))
    labels = sorted(CORE-{'N-G'})
    for mask in range(1, 256):
        negative = [k for i, k in enumerate(labels) if mask & (1 << i)]
        values = [sum(row[k] for k in negative) for row in populations]
        assert gcd(*values) == 1
    print('clean pieces', len(clean), 'core tables', 255)
    for g in extra:
        print('extra', len(g), dict(sorted(histogram(g).items())))
    singular = {
        'NP-GS': pad(theta(3, 4, 5), (4,)),
        'PQ-GS': pad(a, (1, 8)),
        'Q-GS': pad(b, (4, 12, 20)),
        'q-G': pad(cycle(7), (0, 1)),
        'N-GU': pad(cycle(8), (0, 1, 2)),
        'N-GV': pad(cycle(8), (0, 2)),
        'Qp-G': pad(theta(3, 4, 4), (6, 9)),
    }
    for name, g in singular.items():
        row = histogram(g)
        assert row[name] == 1
        allowed = CORE | (HARD if name in TINY else set())
        assert set(row)-allowed == {name}
        print(name, len(g), dict(sorted(row.items())))
    return all_pieces + list(singular.values())


def read_region(g, comp, h):
    """Complete every unused port in a single region by a private cap."""
    xs = sorted(comp)
    index = {x: i for i, x in enumerate(xs)}
    stub = [index[x] for x in xs for _ in range(len(g[x])-len(h[x]))]
    local = [{index[y] for y in h[x]} for x in xs]
    completed = pad(local, stub)
    assert valid(completed)
    for i, x in enumerate(xs):
        assert profile(completed, i) == profile(g, x)
    assert all(profile(completed, i) == 'N-G' for i in range(len(xs), len(completed)))


def inspect(g):
    assert valid(g)
    h = short(g)
    sizes = []
    for comp in parts(h):
        read_region(g, comp, h)
        sizes.append(len(comp))
        if len(comp) > 46:
            assert all(profile(g, r) in CORE | HARD | TINY for r in comp)
    return sizes


def strong(g, r):
    a, b, c, d = layers(g, r)
    return (all(len(g[x]) == 3 for x in {r} | a | b | c)
            and all(g[x] & c for x in c)
            and any(len(g[y]) == 3 and g[y] <= c for y in d))


def chains():
    a, b, c = controls()[-3:]
    c = union(cycle(7), c)
    edge(c, 3, 11)
    edge(c, 5, 19)
    rows = [('NP-GS', a, ((4, 6), (5, 11)), 7, 8),
            ('PQ-GS', b, ((3, 17), (10, 24)), 4, 4),
            ('Q-GS', c, ((0, 1), (2, 4)), 2, 2)]
    for name, g, links, count, end in rows:
        n = len(g)
        dm = dist(g)
        spans = [dm[links[0][j]][links[1][j]] for j in (0, 1)]
        assert sum(spans) in (5, 6)
        assert inspect(g) == [n]
        h = chain(g, 11, links)
        assert inspect(h) == [11*n]
        counts = []
        for k in range(11):
            sites = [r for r in range(n*k, n*(k+1)) if profile(h, r) == name]
            assert not any(strong(h, r) for r in sites)
            counts.append(len(sites))
        assert counts == [end] + [count]*9 + [end]
        print(name, n, spans, counts)
    for n in (7, 8):
        h = chain(cycle(n), 12, ((1, 0),))
        assert inspect(h) == [n]*12
        print('bridges', n, dict(sorted(histogram(h).items())))


if __name__ == '__main__':
    sizes = [max(inspect(g)) for g in corrections()]
    assert max(sizes) <= 46
    print('maximum correction region', max(sizes))
    chains()
