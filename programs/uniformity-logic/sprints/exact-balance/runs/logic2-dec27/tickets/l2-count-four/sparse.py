"""Direct grouping of three-step words and exhaustive small twisted cubic sites."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random
from six import cycles, edge, graph, inverse, record, votes
from contacts import direct, layers


def summary(words, flags):
    """For roots passing the tree and minimum-degree tests, M >= 23."""
    def forward(w):
        return all(a[1] != b[0] for a, b in zip(w, w[1:]))

    children = Counter(w[:-1] for w in words if w)
    shell = [w for w in words if len(w) == 2 and forward(w)]
    assert min(children[w] for w in words if len(w) <= 2 and forward(w)) >= 2
    rows = set()
    paths = [w for w in words if len(w) == 3 and forward(w)]
    for w in paths:
        k = sum(w+inverse(v) in flags for v in paths)
        assert k >= 1
        rows.add((k < len(shell), k < children[w]))
    return frozenset(rows)


def literal(g, r):
    _, b, c = layers(g, r)
    return frozenset((bool(b-g[x]), bool(g[x]-b)) for x in c)


def edges(g):
    return {edge(x, y) for x, nb in enumerate(g) for y in nb}


def reps(g, selected):
    raw = [sorted(vs) for vs in g]
    words, flags, _ = record(raw, 6, selected)
    return [summary(w, f) for w, f in zip(words, flags)]


def network(h, links, bits, pad=False):
    """Two poles at each site and one shared pair for each link."""
    es = []
    for j, ((u, v), flip) in enumerate(zip(links, bits)):
        a, b = 2*h+2*j, 2*h+2*j+1
        es.extend([(a, b), (2*u, a), (2*u+1, b),
                   (2*v+flip, a), (2*v+1-flip, b)])
    if pad:
        assert h % 6 == 0
        for i in range(5*h, 6*h, 6):
            es.extend((i+j, i+(j+1) % 6) for j in range(6))
    return graph((6 if pad else 5)*h, es)


def opposite(g):
    """Recover the pole pairs from the common opposite multiplicities."""
    count = Counter()
    for f in cycles(g):
        assert len(f) == 6
        adj = defaultdict(set)
        for a, b in f:
            adj[a].add(b)
            adj[b].add(a)
        for a in adj:
            reached = {a} | adj[a] | set().union(*(adj[b] for b in adj[a]))
            b, = set(adj)-reached
            if a < b:
                count[a, b] += 1
    assert all(c in (1, 3) for c in count.values())
    return {pair for pair, c in count.items() if c == 3}


def labelled_forms(g, h):
    poles = sorted(opposite(g))
    assert poles == [(2*i, 2*i+1) for i in range(h)]
    owner = {v: i for i, pair in enumerate(poles) for v in pair}
    decoration = {}
    for u in set(range(len(g)))-set(owner):
        v, = g[u]-set(owner)
        if v < u:
            continue
        x, y = g[u] & set(owner)
        e = edge(owner[x], owner[y])
        assert e not in decoration
        decoration[e] = (x % 2) ^ (y % 2)
    return decoration


def hex_with_spokes(cubic):
    # Every hexagon vertex has a third neighbour, or all remain degree two.
    es = [(i, (i+1) % 6) for i in range(6)]
    es += [(6+i, 6+(i+1) % 42) for i in range(42)]
    if cubic:
        es += [(i, 6+7*i) for i in range(6)]
    return graph(48, es)


def check():
    # Width-independent recovery, including every twist on a triangular site graph.
    K4 = list(combinations(range(4), 2))
    prism = list(combinations(range(3), 2))+list(combinations(range(3, 6), 2))
    prism += [(i, i+3) for i in range(3)]
    bip = list(product(range(3), range(3, 6)))
    cases = 0
    for h, ls in ((4, K4), (6, prism), (6, bip)):
        for bits in product((0, 1), repeat=len(ls)):
            g = network(h, ls, bits)
            assert labelled_forms(g, h) == dict(zip(ls, bits))
            cases += 1
    print("all flips recovered", cases)

    # Full flags vs direct contacts and literal set refinement.
    seen = {}
    total = 0
    for g in (hex_with_spokes(False), hex_with_spokes(True),
              network(6, prism, [0]*9, True), network(6, bip, [1]*9, True)):
        full = reps(g, edges(g))
        for r, rows in enumerate(full):
            assert rows == literal(g, r)
            key = (tuple(sorted(len(g[v]) for v in g[r])), rows)
            truth = direct(g, r)
            assert seen.setdefault(key, truth) == truth
            total += 1
    print("full contact checks", total, "keys", len(seen))

    for cubic in [True, False]:
        g = hex_with_spokes(cubic)
        all_edges = edges(g)
        full = reps(g, all_edges)
        cut = reps(g, all_edges-{(0, 1)})
        assert (cut == full) == cubic
    g = network(6, prism, [0]*9, True)
    all_edges = edges(g)
    rng = Random(641)
    want = set(range(12)) | set(range(30, 36))
    assert votes(g, all_edges, rng) == want
    assert reps(g, all_edges)[0] != reps(g, all_edges-{(0, 12)})[0]
    # Every core and padding edge is essential for this support.
    for e in sorted(all_edges):
        got = votes(g, all_edges-{e}, rng)
        assert got < want
    g[30].add(32)
    g[32].add(30)
    assert votes(g, all_edges, rng) == want-{33, 35}
    print("one-cycle control, three paths,", len(all_edges),
          "single deletions and a strict completion passed")


if __name__ == "__main__":
    check()
