"""Finite checks for the two cut calculations in bt-joins. Uses only Python 3."""

from fractions import Fraction
from itertools import combinations, product


def cube(n):
    return product((0, 1), repeat=n)


def cut(edges, z):
    return sum(z[i] ^ z[j] for i, j in edges)


def edge(i, j):
    return min(i, j), max(i, j)


def paired(vertices):
    it = iter(vertices)
    return tuple(zip(it, it))


def matchings(vertices):
    if not vertices:
        yield ()
        return
    i, *others = vertices
    for h, j in enumerate(others):
        for tail in matchings(others[:h] + others[h + 1:]):
            yield ((i, j),) + tail


def odd_graphs(n):
    # Fill the edges incident to the last vertex by the parity equations.
    edges = list(combinations(range(n - 1), 2))
    for bits in cube(len(edges)):
        graph = {e for e, b in zip(edges, bits) if b}
        for v in range(n - 1):
            if sum(v in e for e in graph) % 2 == 0:
                graph.add((v, n - 1))
        assert all(sum(v in e for e in graph) % 2 for v in range(n))
        yield graph


def shortcut(n, graph):
    # On a spanning forest keep just the edges above odd subtrees.
    # What is removed has all degrees even and can be deleted in cycles.
    parent = {}
    odd = [1] * n
    forest = set()
    for root in range(n):
        if root in parent:
            continue
        parent[root] = None
        order = [root]
        for v in order:
            for u in range(n):
                if u not in parent and edge(u, v) in graph:
                    parent[u] = v
                    order.append(u)
        for v in reversed(order[1:]):
            if odd[v]:
                forest.add(edge(v, parent[v]))
                odd[parent[v]] ^= 1
        assert not odd[root]
    removed = graph - forest
    ends, turns = {}, {}
    for v in range(n):
        assert sum(v in e for e in removed) % 2 == 0
        first, *adj = [u for u in range(n) if edge(u, v) in forest]
        assert len(adj) % 2 == 0
        ends[v] = first
        for a, b in paired(adj):
            turns[a, v] = b
            turns[b, v] = a
    matching, triangles = [], []
    while ends:
        a, b = ends.popitem()
        forest.remove(edge(a, b))
        prev = a
        while (prev, b) in turns:
            c = turns[prev, b]
            forest.remove(edge(b, c))
            triangles.append((a, b, c))
            prev, b = b, c
        assert ends.pop(b) == prev
        matching.append(edge(a, b))
    assert not forest and len(matching) * 2 == n
    return matching, removed, triangles


def check_shortcuts():
    graphs = tests = 0
    for n in (4, 6):
        shores = [z for z in cube(n) if sum(z) % 2]
        for graph in odd_graphs(n):
            graphs += 1
            matching, removed, triangles = shortcut(n, graph)
            for z in shores:
                paid = cut(removed, z) + 2 * sum(
                    z[a] == z[c] != z[b] for a, b, c in triangles)
                assert cut(graph, z) - cut(matching, z) == paid
                tests += 1
    print(f"Shortcuts on {graphs} odd graphs, {tests} odd-shore tests")


def check_boundary():
    # For each yes graph on four vertices choose one contained odd graph.
    # For each no graph pick one odd component. Both choices precede pairing.
    n = 4
    edges = tuple(combinations(range(n), 2))
    factors = list(odd_graphs(n))
    yes, no = [], []
    for bits in cube(len(edges)):
        graph = {e for e, bit in zip(edges, bits) if bit}
        remaining = set(range(n))
        parts = []
        while remaining:
            part = [remaining.pop()]
            for v in part:
                adj = {u for u in remaining if edge(u, v) in graph}
                remaining -= adj
                part.extend(adj)
            parts.append(part)
        odd = next((p for p in parts if len(p) % 2), None)
        factor = next((f for f in factors if f <= graph), None)
        assert (odd is None) == (factor is not None)
        if odd is None:
            yes.append((graph, factor))
        else:
            z = tuple(int(i in odd) for i in range(n))
            q = {e for e in edges if not cut([e], z)}
            assert graph <= q
            no.append((graph, q, z))
    for x, factor in yes:
        for y, q, z in no:
            # The same shift cancels from both sides.
            assert len(x - y) == (cut(factor, z) + len((x - factor) - y)
                                  + len(factor & (q - y)))
    print(f"Oriented boundary for {len(yes)*len(no)} yes/no pairs")


def check_stars():
    trials = survivors = tests = 0
    for n in (6, 8, 10):
        # One representative up to permuting vertices.
        outside = paired(range(4, n))
        graph = ((0, 1), (0, 2), (0, 3)) + outside
        triples = [set((a, b, leaf)) for a, b in outside for leaf in (1, 2, 3)]
        tight = [tuple(int(i in t) for i in range(n)) for t in triples]
        assert all(cut(graph, z) == 1 for z in tight)
        for matching in matchings(range(n)):
            trials += 1
            passes = all(cut(matching, z) == 1 for z in tight)
            assert passes == set(outside).issubset(matching)
            if not passes:
                continue
            survivors += 1
            for z in cube(n):
                if sum(z) % 2:
                    k = sum(b != z[0] for b in z[1:4])
                    residual = cut(graph, z) - cut(matching, z)
                    assert residual in ((0,), (0,), (0, 2), (2,))[k]
                    tests += 1
    assert survivors == 9
    print(f"Tight triples on {trials} matchings, {survivors} survivors, "
          f"{tests} residuals")


def check_pins():
    tests = 0
    for d in (3, 4):
        for i, j in combinations(range(d), 2):
            for bits in cube(2):
                total = 0
                for z in cube(d):
                    if (z[i], z[j]) != bits:
                        continue
                    k = sum(b != z[0] for b in z[1:])
                    total += (2 * (k == 2) - 1 if d == 3
                              else (k == 3) - (k == 1))
                assert total <= 0
                tests += 1
    print(f"Nonpositive conditional sums for {tests} assignments to two bits")


def copies(h):
    graph = [(i, i + j) for i in range(0, 4*h, 4) for j in (1, 2, 3)]
    return graph + [(4*h, 4*h + 1)]


def check_broken():
    # Small pointwise tests include laws that would violate admissibility.
    h = 2
    graph = copies(h)
    component_cuts = [(a,)*4 + (b,)*4 + (1, 0) for a, b in cube(h)]
    assert all(cut(graph, z) == 1 for z in component_cuts)
    trials = tests = 0
    for matching in matchings(range(4*h + 2)):
        trials += 1
        external = [(i//4, j//4) for i, j in matching if i//4 != j//4]
        broken = {v for e in external for v in e if v < h}
        b = len(external)
        assert len(broken) <= b
        assert sum(cut(matching, z) for z in component_cuts) >= 2*b
        for bits in cube(4):
            z = bits*h + (1, 0)
            k = sum(a != bits[0] for a in bits[1:])
            assert cut(graph, z) == 1 + k*h
            if k in (1, 3):
                assert h - b <= cut(matching, z) <= h + 1 + b
                tests += 1
    print(f"Whole components for {trials} matchings, {tests} split bounds")


def check_attenuation():
    for q in (1, 2, 4):
        alpha = Fraction(1, q)
        h = 12*q
        graph = copies(h)
        base = list(paired(range(4*h + 2)))
        altered = base.copy()
        altered[0], altered[2] = (0, 4), (1, 5)
        # Swapping adds at most two crossings. Every odd cut costs at
        # least one in the graph. This mixture is admissible on all cuts.
        beta = min(Fraction(1), (q - 1)*Fraction(1, 2))
        assert alpha*(1 + 2*beta) <= 1
        samples = [[] for _ in range(4)]
        for bits in cube(4):
            z = bits*h + (1, 0)
            k = sum(a != bits[0] for a in bits[1:])
            avg = (1-beta)*cut(base, z) + beta*cut(altered, z)
            r = cut(graph, z) - alpha*avg
            assert 0 <= r <= 3*h+1
            samples[k].append(r)
        r0, r1, r2, r3 = [sum(s)/len(s) for s in samples]
        assert r3 - 3*r1 >= alpha*h
        assert (r3 - 3*r1)/(8*(3*h + 1)) >= alpha/32
        print(f"Multiplier {alpha}, swap probability {beta}, "
              f"{h} stars, gap {r3 - 3*r1}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    check_shortcuts()
    check_boundary()
    check_stars()
    check_pins()
    check_broken()
    check_attenuation()
