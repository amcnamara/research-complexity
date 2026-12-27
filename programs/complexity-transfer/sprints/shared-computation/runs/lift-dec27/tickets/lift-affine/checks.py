"""Adverse finite checks for the two counts and the span bound. Python 3.12+."""

from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
from random import Random
from runpy import run_path


def parity(x):
    return x.bit_count() % 2


def projection():
    """Check a previous affine router symbolically, then project by all edge parities."""
    path = Path(__file__).resolve().parents[1] / "lift-girth" / "bypass.py"
    assert sha256(path.read_bytes()).hexdigest() == (
        "0e03ffc04166ce1f7a078446d1d1ee2eda4ad6f4e3356426cf62d1c3210ec7df")
    old = run_path(str(path))
    source, blocks, edges = old["source_k4"](0)
    graph = old["Graph"]()
    for start in graph.core(blocks, edges, 1):
        graph.deliver(*start)
    assert max(map(len, graph.adj)) == 3
    old["verify"](graph, source)
    wires = [(u, v, gate, word - old["ONE"])
             for u, ns in enumerate(graph.adj)
             for v, (gate, word) in ns.items() if u < v]
    stars = [sum(1 << i for i in star) for star, _ in source]
    cases = two = multi = 0
    for row in product(range(3), repeat=6):
        boundary = defaultdict(int)
        enabled = []
        for u, v, gate, cells in wires:
            if not cells or not all(row[e] in vals for e, vals in gate):
                continue
            assert all(row[z//3] == z % 3 for z in cells)
            labels = sum(1 << (z//3) for z in cells)
            boundary[u] ^= labels
            boundary[v] ^= labels
            enabled.append((u, v, labels))
        active = {w: graph.outputs[w] for w in boundary if boundary[w]}
        assert sorted(active.values()) == list(range(4))
        assert all(boundary[w] == stars[v] for w, v in active.items())
        for f in range(64):
            adj = defaultdict(set)
            for u, v, labels in enabled:
                if parity(f & labels):
                    adj[u].add(v)
                    adj[v].add(u)
                    multi += labels.bit_count() > 1
            odd = {w for w in adj if len(adj[w]) % 2}
            assert odd == {w for w, v in active.items() if parity(f & stars[v])}
            cases += 1
            if len(odd) == 2:
                a, b = sorted(odd)
                # The odd vertices in this example are leaves.
                assert len(adj[a]) == len(adj[b]) == 1
                prev, here = a, next(iter(adj[a]))
                seen = {a}
                while here != b:
                    assert here not in seen and len(adj[here]) == 2
                    seen.add(here)
                    nxt, = adj[here] - {prev}
                    prev, here = here, nxt
                two += 1
    assert multi and two == 729 * 48
    print("row-projections, two-end cases, retained multi-label incidences:", cases, two, multi)


def record(labels, seen, f, direction):
    return tuple((direction, f >> e & 1)
                 for e in range(labels.bit_length()) if (labels & ~seen) >> e & 1)


def decoder():
    """For every parity vector, stop at every prefix, then group by padded tape.

    Each sample is a full binary tree of forward choices. Also test a collision
    if the degree-two hypothesis is dropped at a fork with known labels.
    """
    rng = Random(1873)
    traces = collisions = 0
    for _ in range(200):
        # Root edge is numbered 1. All tests are fixed before f varies.
        m = 7
        label = [0]
        for q in range(1, 64):
            candidates = rng.sample(range(m), rng.randint(1, 3))
            label.append(sum(1 << e for e in candidates))
        opened = [rng.random() > .07 for _ in label]
        opened[1] = True
        tapes = {}
        for f in range(1 << m):
            def legal(q):
                return opened[q] and parity(label[q] & f)

            if not legal(1):
                continue
            q, seen, code, route = 1, 0, (), ()
            while True:
                code += record(label[q], seen, f, q % 2 if q > 1 else 0)
                seen |= label[q]
                route += (q,)
                assert len(code) == seen.bit_count()
                for d in range(len(code), m+1):
                    key = d, code + ((0, 0),)*(d-len(code))
                    other, prior = tapes.get(key, ((), 0))
                    length = min(len(route), len(other))
                    assert route[:length] == other[:length]
                    assert (seen | prior).bit_count() <= d
                    collisions += bool(other) and len(route) != len(other)
                    if len(route) > len(other):
                        tapes[key] = route, seen
                traces += 1
                if 2*q >= len(label) or legal(2*q) == legal(2*q+1):
                    break
                q = 2*q + int(legal(2*q+1))
    assert collisions
    # Both arms of a retained degree-three fork repeat the old label.
    # Choose forward option zero after each arm, reading distinct new
    # labels with identical parities. This defeats containment as well.
    def unsafe(branch):
        seen, code = 0, ()
        for direction, labels in ((0, 1), (branch, 1), (0, 2 << branch)):
            assert parity(7 & labels)
            code += record(labels, seen, 7, direction)
            seen |= labels
        return code, seen
    left, a = unsafe(0)
    right, b = unsafe(1)
    assert left == right and (a | b).bit_count() == 3 > len(left)
    print("valid prefixes, differing-length comparisons on the same tape:", traces, collisions)


def anchors():
    # A cycle of length 240 with a binary tree of depth two attached
    # at every third vertex. This exercises the disjoint ball selection.
    g, r = 240, 6
    edges = [(i, (i+1) % g) for i in range(g)]
    for i in range(0, g, 3):
        u = g + i
        edges.extend([(i, u), (u, u+1), (u, u+2)])
    adj = defaultdict(set)
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    assert max(map(len, adj.values())) == 3

    def ball(v, depth):
        nodes, front = {v}, {v}
        for _ in range(depth):
            front = {u for w in front for u in adj[w]} - nodes
            nodes |= front
        return nodes

    small = {v: ball(v, r) for v in adj}
    paths = []

    def visit(p):
        if len(p) == r+1:
            if p[0] < p[-1]:
                paths.append((set(p), {frozenset(e) for e in zip(p, p[1:])}))
            return
        for u in adj[p[-1]] - set(p):
            visit(p + [u])

    for v in adj:
        visit([v])
    rng = Random(853)
    hit = 0
    for _ in range(10):
        marked = {frozenset(e) for e in edges if rng.random() < .54}
        for L in range(1, r):
            a = (r+L-1)//L
            covered, chosen = set(), set()
            for center, area in small.items():
                if center in covered or sum(e <= area for e in marked) < a:
                    continue
                covered |= ball(center, 2*r)
                region = ball(center, 3*r)
                assert sum(len(adj[u] & region) for u in region) == 2*(len(region)-1)

                def cut(u, parent):
                    count = 0
                    for v in (adj[u] & region) - {parent}:
                        child = cut(v, u)
                        if child is not None:
                            count += child + int(frozenset((u, v)) in marked)
                    if count >= a:
                        chosen.add(u)
                        return None
                    return count

                cut(center, -1)
            assert len(chosen) <= (len(marked)//a)**2
            for vertices, links in paths:
                if len(links & marked) >= a:
                    assert vertices & chosen
                    hit += 1
    print("dense paths hit:", hit)


def intervals():
    """Test overlap absorption with repeated spans and expanding chains."""
    rng = Random(2727)
    tests = jumps = 0
    for _ in range(4000):
        points = [rng.randrange(80)]
        for _ in range(40):
            delta = rng.randrange(-1, 2) * (1 << rng.randrange(7))
            points.append(max(0, min(79, points[-1]+delta)))
        spans = [tuple(sorted(pair)) for pair in zip(points, points[1:])]
        cap = rng.randrange(1, 6)
        width = lambda s: s[1]-s[0]+1
        bad = set()
        for i, s in enumerate(spans):
            if width(s) <= cap:
                continue
            near = spans[max(0, i-1):i+2]
            if any(width(t) >= 2*width(s) for t in near):
                jumps += 1
            else:
                bad.add((min(t[0] for t in near), max(t[1] for t in near)))
        enlarged = {z for t in bad for z in range(t[0]-width(t), t[1]+width(t)+1)}
        assert all(width(s) <= cap or set(range(s[0], s[1]+1)) <= enlarged for s in spans)
        assert max(points)-min(points)+1 <= cap*len(set(spans)) + 3*sum(map(width, bad))
        tests += 1
    print("interval families, growth steps:", tests, jumps)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require assertions")
    decoder()
    projection()
    anchors()
    intervals()
