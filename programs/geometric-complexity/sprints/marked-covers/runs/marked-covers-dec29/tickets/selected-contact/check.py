"""Nonregular tests for the contact selector. Run with python3 -B check.py."""
from collections import defaultdict
from itertools import combinations, permutations
from pathlib import Path
import runpy

from selector import Forest, edge, select

# Reuse the previous independently indexed face and lifted-tour routines.
lift = runpy.run_path(str(Path(__file__).resolve().parents[1] / "lifted-linking/check.py"))
inverse, then = lift["inverse"], lift["then"]
determinant = lift["determinant"]


def setup(generators, identity, flip):
    # Source tags distinguish the two summands. Copy the actual gluing map
    # by reading off the images of the vertices of each original tetrahedron.
    tagged = list(lift["source"](len(generators)))
    tetrahedra = [t for _, t in tagged]
    transports = {}
    seams = set()
    for c, generator in enumerate(generators):
        orig = [x for i, x in enumerate(lift["product_tets"]())
                if len(generators) == 1 or i != 12]
        image = [(slab, t) for (k, slab), t in tagged if k == c]
        for (slab, s), (sl, t) in zip(orig, image, strict=True):
            assert slab == sl
            for i, j in combinations(range(4), 2):
                a, b = t[i], t[j]
                hit = (s[i] // 4, s[j] // 4) == (2, 0)
                p = generator if hit else identity
                if hit:
                    seams.add(edge(a, b))
                assert transports.setdefault((a, b), p) == p
                assert transports.setdefault((b, a), inverse(p)) == inverse(p)

    # A simple circle on vertex 3 in each copy, away from the puncture.
    # Distinct loops have no common vertex.
    required, gaps = [], []
    for c in range(len(generators)):
        v = 3 + 12*c
        required.extend([(v, v+4), (v+4, v+8)])
        gaps.append((v, v+8))
    old = {edge(*e) for e in transports}
    order = sorted(old - set(gaps), key=lambda e: (e in seams, e), reverse=flip)
    forest, tree = Forest(), set()
    for e in required + order:
        if forest.join(*e):
            tree.add(e)
    assert set(required) <= tree and set(gaps).isdisjoint(tree)
    assert bool(tree & seams) == flip

    # Transport in the old graph, computed before building any contact labels.
    adj = defaultdict(list)
    for i, j in tree:
        adj[i].append(j)
        adj[j].append(i)
    root = 3
    paths, pending = {root: identity}, [root]
    while pending:
        i = pending.pop()
        for j in adj[i]:
            if j not in paths:
                paths[j] = then(paths[i], transports[i, j])
                pending.append(j)
    words = {(a, b): then(then(paths[a], transports[a, b]), inverse(paths[b]))
             for a, b in old - tree}
    if not flip:
        assert [words[e] for e in gaps] == [inverse(g) for g in generators]
    return tetrahedra, tree, root, gaps, words


def expected_matrix(words, weights, identity):
    result = [[0 for _ in identity] for _ in identity]
    for e, w in weights.items():
        for i, j in enumerate(words[e]):
            result[i][i] += 2*w
            result[i][j] -= w
            result[j][i] -= w
    return result


def torsion(a, q):
    return abs(determinant([[int(i == j) + q*v for j, v in enumerate(row)]
                           for i, row in enumerate(a)]))


def fixture(generators, options):
    d = len(generators[0])
    identity = tuple(range(d))
    contacts, disks, turns, incoming, transport = lift["circuits"](
        len(generators), generators, identity)
    for flip, gap in options:
        tets, tree, root, chosen, words = setup(generators, identity, flip)
        model = select(tets, tree, root, [(*e, 1) for e in chosen], gap)
        switches = set(model["switches"])
        reserved = {(a, b): (t, sign, ell) for a, b, t, sign, ell in model["reserved"]}
        assert reserved.keys() == words.keys()
        assert len(switches) == len(disks)-1
        assert all(ell == -int(e in chosen) for e, (_, _, ell) in reserved.items())
        pairs = lift["trace"](contacts, turns, incoming, transport, switches, identity)
        sigmas = {t: then(a, inverse(b)) for t, (a, b) in pairs.items()}
        carried = {e: sigmas[t] if sign == 1 else inverse(sigmas[t])
                   for e, (t, sign, ell) in reserved.items()}
        # Require one change of root labels valid on ALL original chords.
        changes = [u for u in permutations(identity)
                   if all(then(words[e], u) == then(u, carried[e]) for e in words)]
        assert changes
        u = changes[0]
        deck = [v for v in permutations(identity)
                if all(then(g, v) == then(v, g) for g in generators)]
        assert len(changes) == len(deck)
        tests = [{}, {chosen[0]: 1}, {chosen[0]: -1}, dict.fromkeys(chosen, 1),
                 {e: (-1)**i for i, e in enumerate(chosen)},
                 {e: i % 5 - 2 for i, e in enumerate(sorted(words))}]
        sizes = []
        for weights in tests:
            links = dict.fromkeys(pairs, 0)
            for e, w in weights.items():
                links[reserved[e][0]] = -w
            observed = lift["count"](pairs, sigmas, links, identity)
            expect = expected_matrix(words, weights, identity)
            assert [[observed[u[i]][u[j]] for j in identity] for i in identity] == expect
            sizes.append(torsion(observed, 30))
        assert sizes[0] == 1
        if generators[0] == (1, 0):
            assert sizes[1:3] == [121, 119]
        if not flip and generators == [(1, 0, 2), (0, 2, 1)]:
            assert sizes[3] == 61*181
            same = {e: generators[0] for e in chosen}
            assert torsion(expected_matrix(same, tests[3], identity), 30) == 241
        print(f"degree={d} deck={len(deck)} flip={flip} gap={gap} "
              f"chords={len(words)} visits={len(turns)} orders={sizes}")


if __name__ == "__main__":
    fixture([(1, 0)], [(False, g) for g in range(8)])
    fixture([(1, 0, 2), (0, 2, 1)], [(False, 0), (True, 7)])
    fixture([(1, 0, 2), (1, 2, 0)], [(False, 3), (True, 4)])
    fixture([(1, 2, 3, 4, 0), (1, 0, 2, 4, 3)], [(False, 1), (True, 6)])
