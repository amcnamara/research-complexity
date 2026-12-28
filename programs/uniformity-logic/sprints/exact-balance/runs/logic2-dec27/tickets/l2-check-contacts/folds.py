"""Small inverse-fold and long cut tests with literal vertex identities.

A star is (pole, three tips). A link is a pair of such stars, with tips
matched in their displayed order. All names in the examples are integers.
"""

from collections import defaultdict
from itertools import permutations, product


def edge(x, y):
    assert x != y
    return tuple(sorted((x, y)))


def middles(link):
    a, b = link
    return {edge(x, y) for x, y in zip(a[1:], b[1:])}


def edges(link):
    assert len(set(sum(link, ()))) == 8
    return middles(link) | {edge(s[0], x) for s in link for x in s[1:]}


def neighbors(es):
    g = defaultdict(set)
    for x, y in es:
        g[x].add(y)
        g[y].add(x)
    assert max(map(len, g.values()), default=0) <= 3
    return g


def quotient(es, groups):
    g = neighbors(es)
    p = {x: x for x in g}
    slot = {x: 0 for x in g}
    used = set()
    for group in groups:
        assert not used.intersection(group)
        used.update(group)
        for i, x in enumerate(group):
            p[x], slot[x] = min(group), i
    bundles = defaultdict(set)
    for x, y in es:
        a, b = sorted(((p[x], slot[x]), (p[y], slot[y])))
        bundles[a[0], b[0]].add((a[1], b[1]))
    old = {(p[x], slot[x]): x for x in g}
    assert len(old) == len(g)
    assert es == {edge(old[u, i], old[v, j]) for (u, v), pairs in bundles.items()
                  for i, j in pairs}
    result = {(x, y) for x, y in bundles if x != y}
    neighbors(result)
    return p, result


def image(p, link):
    return tuple(tuple(p[x] for x in s) for s in link)


def star(i):
    return tuple(range(4*i, 4*i+4))


def first(choices, keep):
    es = set().union(*(edges(e) for e in choices+keep))
    pairs = {edge(a[0], b[0]) for a, b in choices}
    pairs |= set().union(*(middles(e) for e in choices))
    p, simple = quotient(es, sorted(pairs))
    rest = [image(p, e) for e in keep]
    for e in rest:
        assert edges(e) <= simple
    return simple, rest


def special():
    a, b, c, d = map(star, range(4))
    # Shared tips on a complete middle edge. Also share two or three edges.
    for i in (1, 2, 3):
        s = (c[0],)+a[1:1+i]+c[1+i:]
        t = (d[0],)+b[1:1+i]+d[1+i:]
        g, _ = first([(a, b), (s, t)], [])
        assert len(g) == 6 and len(neighbors(g)) == 8-i
    # External twins. Their two matchings become one geometric list entry.
    clone = (d[0],)+c[1:]
    g, links = first([(a, b)], [(a, c), (a, clone)])
    adj = neighbors(g)
    assert adj[c[0]] == adj[d[0]]
    p, h = quotient(g, [(c[0], d[0])])
    assert len({image(p, e) for e in links}) == 1
    assert h == edges(image(p, links[0]))
    # A pair with two distinct matchings sharing at most one edge.
    tests = 0
    for tips in permutations(d[1:]):
        if tips == d[1:]:
            continue
        g, ll = first([(a, b), (c, d)], [(a, c), (b, (d[0],)+tips)])
        assert len(middles(ll[0]) | middles(ll[1])) in (5, 6)
        assert len(g) >= 11
        assert not quotient(g, [sorted(neighbors(g))])[1]
        tests += 1
    print("Shared, twin, multiple", 3, 1, tests)


def cuts(n, ring):
    # Start with twice n stars. Fold alternate transitions. In the path
    # case connect two free tips at opposite ends by an unlisted edge.
    stars = [star(i) for i in range(2*n)]
    choices = list(zip(stars[::2], stars[1::2]))
    keep = [(stars[2*i+1], stars[2*i+2]) for i in range(n-1)]
    if ring:
        target = stars[0]
        twist = (target[0], target[2], target[3], target[1])
        keep.append((stars[-1], twist))
    es, links = first(choices, keep)
    if not ring:
        es.add(edge(links[0][0][1], links[-1][1][1]))
    g = neighbors(es)
    if ring and n <= 6:
        assert not quotient(es, [sorted(g)])[1]
        return 0, 0, 0
    cut = set(range(n)) if ring else set(range(6, n-7))
    removed = set().union(*(middles(links[i]) for i in cut))
    assert len(removed) == 3*len(cut)
    groups = []
    start = 0
    for end in sorted(cut | {n-1}):
        segment = [stars[2*i] for i in range(start, end+1)]
        assert 1 <= len(segment) <= 13
        groups.extend(zip(*segment))
        start = end+1
    p, ordinary = quotient(es-removed, groups)
    extra = {edge(p[links[i][0][0]], p[links[i][1][0]]) for i in cut}
    assert len(extra) == len(cut)
    assert max(map(len, neighbors(extra).values()), default=0) <= 2
    assert not ordinary.intersection(extra)
    # Use explicit edge identities for free reduction. Unlike a tree of
    # port walks we can compare this to actual vertex equality as a control.
    checks = closed = 0

    def walk(root, x, stack, crossed, budget):
        nonlocal checks, closed
        if crossed:
            assert (x == root) == (not stack)
            checks += 1
            closed += x == root
        if budget:
            for y in g[x]:
                step = edge(x, y)
                rest = stack[:-1] if stack and stack[-1] == step else stack+(step,)
                walk(root, y, rest, crossed or step in removed, budget-1)

    for x in g:
        walk(x, x, (), False, 5)
    return len(cut), checks, closed


if __name__ == "__main__":
    special()
    data = [cuts(n, ring) for n, ring in product((6, 7, 12, 13, 14, 15, 20), (0, 1))]
    print("Cuts, crossing walks, returns", tuple(map(sum, zip(*data))))
