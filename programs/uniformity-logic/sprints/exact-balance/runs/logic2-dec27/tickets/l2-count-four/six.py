"""Test the rank-four saturation rule before and after completing a six-cycle support."""
from collections import Counter, defaultdict
from hashlib import sha256
from math import factorial
from pathlib import Path
from random import Random
import sys

tickets = Path(__file__).resolve().parents[1]
for relative, digest in {
    "l2-local-four/hexagons.py": "45312439c1c80b5fe7af9f1006adbf96faddf1eb9d6bc6dd60562ba8499bb2cc",
    "l2-local-four/contacts.py": "ca0ceb8306a36279e68d47bcf48f4e1c7c87465b8bafd9a42b6c6194ced298ec",
    "l2-count/walks.py": "df69db505a8f4e797b264d1d80473a15fd68b5cd239f0f1e7042db4186e5c586",
    "l2-count/assembly.py": "5c4cc8c9e4484ce01edd2b9aed127e9077d66624718bd8e326650b3dc14f83f3",
}.items():
    assert sha256((tickets / relative).read_bytes()).hexdigest() == digest
sys.path[:0] = [str(tickets/"l2-local-four"), str(tickets/"l2-count")]
from hexagons import build, cycles, edge, graph, succeeds
from walks import inverse, record


def score(words, flags):
    two = [inverse(w) for w in words if len(w) == 2]
    short = [inverse(w) for w in words if len(w) < 2]+two
    extensions = defaultdict(list)
    for w in words:
        if len(w) == 4:
            extensions[w[:3]].append(w)
    for u, children in extensions.items():
        if any(x[1] == y[0] for x, y in zip(u, u[1:])):
            continue
        if any(u+suffix in flags for suffix in short):
            continue
        if all(any(v+suffix in flags for suffix in two) for v in children):
            return True
    return False


def votes(g, chosen, rng):
    lists = [list(row) for row in g]
    for row in lists:
        rng.shuffle(row)
    words, flags, _ = record(lists, 6, chosen)
    return {i for i in range(len(g)) if score(words[i], flags[i])}


def recover(g, faces):
    # Use graph degrees and cycle membership alone. Recover the cyclic
    # order of links at each site up to rotation.
    mult = Counter(x for f in faces for x in {v for e in f for v in e})
    centers = {x for x in range(len(g)) if mult[x] == 3}
    outgoing = {}
    corners = defaultdict(dict)
    for f in faces:
        vs = {x for e in f for x in e}
        if not vs & centers:
            continue
        o, = vs & centers
        c, = [v for v in vs if len(g[v]) == 2]
        t, = g[c] & g[o]
        s, = (g[o] & vs)-{t}
        a, = (g[s] & vs)-{o}
        b, = (g[c] & vs)-{t}
        outgoing[a] = o, s
        corners[o][s] = t, b
    links = defaultdict(dict)
    for a, (o, s) in outgoing.items():
        _, b = corners[o][s]
        z, = g[b]-g[a]-{a} - {x for x in g[b] if g[x] & g[o]}
        dest, = g[z]-{b}
        p, u = outgoing[dest]
        links[o][s] = p
        assert (g[corners[p][u][1]] & g[a])
    assert all(set(links[o]) == g[o] for o in centers)
    assert all(len(set(links[o].values())) == 3 for o in centers)
    return {o: {links[o][s]: links[o][t] for s, (t, b) in cs.items()}
            for o, cs in corners.items()}


def opposite(g, faces):
    out = {}
    for f in faces:
        adj = defaultdict(set)
        for u, v in f:
            adj[u].add(v)
            adj[v].add(u)
        for x in adj:
            if len(g[x]) == 2:
                near = {x} | adj[x] | set().union(*(adj[y] for y in adj[x]))
                r, = set(adj)-near
                assert x not in out
                out[x] = (r, f)
    return out


def run():
    rng = Random(3701)
    h = graph(6, [(a, b) for a in range(3) for b in range(3, 6)])
    g, wins, private, edges = build(h)
    faces = cycles(g)
    assert faces == set(wins)
    links = recover(g, faces)
    for i, row in enumerate(h):
        order = sorted(row)
        assert links[13*i] == {13*u: 13*v for u, v in zip(order, order[1:]+order[:1])}
    owner = opposite(g, faces)
    assert {x for x in range(120) if len(g[x]) == 2} == set(owner)
    assert len({r for r, f in owner.values()}) == len(owner) == 60

    # The first chord creates a triangle in the full graph, invisible
    # to the selected flags. The second edge joins different components.
    extras = [edge(96, 98), edge(6, 102)]
    assert all(x in owner and y in owner for x, y in extras)
    trials = 0
    for j in range(len(extras)+1):
        complete = edges | set(extras[:j])
        host = graph(len(g), complete)
        assert votes(host, complete, rng) == {v for v in range(120) if succeeds(host, v)}
        for L in [edges, edges-{next(iter(private.values()))},
                  edges-{e for e in edges if rng.randrange(7) == 0}]:
            expected = {r for x, (r, f) in owner.items() if len(host[x]) == 2 and f <= L}
            assert votes(host, L, rng) == expected
            assert (len(expected) == 60) == (j == 0 and L == edges)
            trials += 1
    # Label multiplier at six sites. There are 70 simple cubic graphs on [6].
    factor, rem = divmod(factorial(120)*2**6*70, factorial(6)*12**4*factorial(4))
    assert not rem
    print("site orders", len(links), "faces", len(faces), "partial tests", trials,
          "full tests", len(extras)+1, "labelled mass bits", factor.bit_length())


if __name__ == "__main__":
    run()
