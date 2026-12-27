"""Read unnumbered decorated radius-two balls from port words alone."""
from collections import Counter, defaultdict
from itertools import combinations, permutations
from random import Random

from assembly import graphs
from walks import edge, inverse, record


def profile(core, inside, rim, adjacent, color):
    # At most three inner vertices. A boundary vertex has only a colour
    # and a set of incident inner positions in the retained structure.
    def describe(order):
        edges = tuple((i, j) for i, j in combinations(range(len(order)), 2)
                      if adjacent(order[i], order[j]))
        outside = tuple(sorted((color(x), tuple(i for i, y in enumerate(order)
                                                if adjacent(x, y))) for x in rim))
        return tuple(map(color, order)), edges, outside

    return (color(core),) + min(map(describe, permutations(inside)))


def via_words(words, flags):
    children = defaultdict(list)
    for w in words:
        if w:
            children[w[:-1]].append(w)

    def color(w):
        return tuple(sorted(len(children[u]) for u in children[w]))

    def equal(u, v):
        return u + inverse(v) in flags

    def adjacent(x, y):
        # Here y is an inner neighbour, so its children have length two.
        return any(equal(x, u) for u in children[y])

    inside = children[()]
    rim = []
    for w in words:
        if len(w) == 2 and w not in flags and not any(equal(w, x) for x in inside+rim):
            rim.append(w)
    return profile((), inside, rim, adjacent, color)


def literal(g, r):
    rim = {v for u in g[r] for v in g[u]} - set(g[r]) - {r}
    return profile(r, g[r], rim, lambda x, y: x in g[y],
                   lambda x: tuple(sorted(len(g[u]) for u in g[x])))


def unmarked(degrees):
    return False, tuple((False, False, d) for d in degrees)


def update(data):
    center, near, edges, far = data
    delta = Counter()

    def correct(degrees, at_root, touches_root, near_indices):
        special = [(False, True, len(near[i])) for i in near_indices]
        if touches_root:
            special.append((True, False, len(center)))
        rest = list(degrees)
        for _, _, d in special:
            rest.remove(d)
        typ = at_root, tuple(sorted(special + [(False, False, d) for d in rest]))
        delta[unmarked(degrees)] -= 1
        delta[typ] += 1

    correct(center, True, False, range(len(near)))
    for i, color in enumerate(near):
        others = [j for j in range(len(near)) if edge(i, j) in edges]
        correct(color, False, True, others)
    for color, inner in far:
        correct(color, False, False, inner)
    return delta


def check(adj, rng):
    g = [list(ns) for ns in adj]
    for ns in g:
        rng.shuffle(ns)
    words, flags, _ = record(g, 4, {edge(i, j) for i, ns in enumerate(g) for j in ns})
    data = [via_words(w, f) for w, f in zip(words, flags)]
    base = Counter(unmarked(x[0]) for x in data)
    for r, x in enumerate(data):
        assert x == literal(g, r)
        got = base.copy()
        got.update(update(x))
        true = Counter((v == r, tuple(sorted((u == r, r in g[u], len(g[u])) for u in g[v])))
                       for v in range(len(g)))
        assert got == true
    return tuple(sorted(Counter(data).items()))


def cycles(parts):
    offset = 0
    g = []
    for n in parts:
        g.extend([{offset+(i-1) % n, offset+(i+1) % n} for i in range(n)])
        offset += n
    return g


if __name__ == "__main__":
    rng = Random(919)
    for n in range(1, 6):
        rows = Counter(check(adj, rng) for adj, _ in graphs(n))
        print(n, "labels", len(rows), "histograms", sum(rows.values()), "graphs")
    for _ in range(32):
        n = rng.randrange(7, 22)
        g = [set() for _ in range(n)]
        for _ in range(3*n):
            i, j = rng.sample(range(n), 2)
            if max(len(g[i]), len(g[j])) < 3:
                g[i].add(j)
                g[j].add(i)
        check(g, rng)
    assert check(cycles([5]*4), rng) == check(cycles([5, 5, 10]), rng)
    print("32 seeded comparisons and the missing rim edge control passed")
