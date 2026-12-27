"""Finite structural checks of the three-port construction. Python 3.12+."""

from collections import Counter, defaultdict
from itertools import combinations, product

M = 3
B = M**3
ALL = tuple(range(M))
ONE = frozenset({-1})
ZERO = ((), frozenset())


def cell(e, j):
    return frozenset({M*e + j})


def total(terms):
    out = frozenset()
    for term in terms:
        out ^= term
    return out


# A block contains its external edge names, its charge and its children.
def grow(star, charge, depth, names, source):
    if not depth:
        source.append((star, charge))
        return star, charge, None, len(source)-1
    links = {ij: next(names) for ij in combinations(range(3), 2)}
    children = []
    for i in range(3):
        boundary = (star[i],) + tuple(links[pair] for pair in links if i in pair)
        children.append(grow(boundary, charge and i == 0, depth-1, names, source))
    return star, charge, (tuple(links.values()), children), None


def source_k4(depth):
    edges = list(combinations(range(4), 2))
    names = iter(range(6, 6*3**depth))
    source = []
    blocks = [grow(tuple(i for i, pair in enumerate(edges) if v in pair),
                   v == 0, depth, names, source) for v in range(4)]
    ends = defaultdict(list)
    for v, (star, _) in enumerate(source):
        assert len(set(star)) == 3
        for e in star:
            ends[e].append(v)
    assert len(ends) == 6*3**depth and all(len(p) == 2 for p in ends.values())
    assert len({tuple(p) for p in ends.values()}) == len(ends)
    for bad in combinations(ends, 2):
        reached, todo = {0}, [0]
        while todo:
            v = todo.pop()
            for e in source[v][0]:
                if e in bad:
                    continue
                w = sum(ends[e])-v
                if w not in reached:
                    reached.add(w)
                    todo.append(w)
        assert len(reached) == len(source)
    return source, blocks, edges


def defect(block, row):
    return total(cell(e, row[e]) for e in block[0]) ^ (ONE if block[1] else frozenset())


def test(row):
    return tuple(sorted((e, (j,)) for e, j in row.items()))


class Graph:
    def __init__(self):
        self.adj = []
        self.charge = set()
        self.outputs = {}
        self.length = 1

    def node(self):
        self.adj.append({})
        return len(self.adj)-1

    def join(self, u, v, signal=ZERO):
        assert u != v and v not in self.adj[u]
        self.adj[u][v] = signal
        self.adj[v][u] = signal

    def path(self, u, v, signal):
        for _ in range(self.length-1):
            z = self.node()
            self.join(u, z, signal)
            u = z
        self.join(u, v, signal)

    def fan(self, before, variables, word, tip):
        """Binary tree for all extensions of the partial address tuple."""
        def rec(row, rest, choices):
            if not rest:
                return tip(row)
            e = rest[0]
            if len(choices) == 1:
                return rec(row | {e: choices[0]}, rest[1:], ALL)
            root = self.node()
            p = len(choices)//2
            for subset in (choices[:p], choices[p:]):
                gate = tuple(sorted(test(row) + ((e, subset),)))
                child = rec(row, rest, subset)
                self.path(root, child, (gate, word))
            return root
        return rec(before, variables, ALL)

    def deliver(self, parent, block, row):
        value = defect(block, row)
        if block[2] is None:
            out = self.node()
            self.outputs[out] = block[3]
            self.path(parent, out, (test(row), value))
            return
        internal, children = block[2]

        def tip(extended):
            a, b = self.node(), self.node()
            pair = defect(children[1], extended) ^ defect(children[2], extended)
            assert len(pair - ONE) == 4 and pair ^ defect(children[0], extended) == value
            self.path(a, b, (test(extended), pair))
            for top, child in zip((a, b, b), children):
                self.deliver(top, child, extended)
            return a

        root = self.fan(row, internal, value, tip)
        self.path(parent, root, (test(row), value))

    def core(self, blocks, edges, length):
        self.length = length
        ports, starts = {}, []
        for v, block in enumerate(blocks):
            star, odd = block[:2]
            for alpha in product(ALL, repeat=3):
                row = dict(zip(star, alpha))
                a, b, c = self.node(), self.node(), self.node()
                ports[v, alpha] = (a, a, b, c)
                z = [cell(e, row[e]) for e in star]
                self.path(a, b, (test(row), z[0] ^ z[1]))
                self.path(b, c, (test(row), total(z)))
                starts.append((c, block, row))

            def tip(row):
                return ports[v, tuple(row[e] for e in star)][3]
            center = self.fan({}, star, ONE if odd else frozenset(), tip)
            if odd:
                self.charge.add(center)
        for e, (u, v) in enumerate(edges):
            for j in ALL:
                roots = []
                for w in (u, v):
                    star = blocks[w][0]

                    def tip(row):
                        return ports[w, tuple(row[f] for f in star)][star.index(e)]
                    roots.append(self.fan({e: j}, tuple(f for f in star if f != e), cell(e, j), tip))
                self.path(*roots, (test({e: j}), cell(e, j)))
        return starts

    def ball(self, u, radius):
        seen = frontier = {u}
        for _ in range(radius):
            frontier = {v for z in frontier for v in self.adj[z]} - seen
            seen = seen | frontier
        return seen

    def complete(self, length):
        # The finite control uses a cubic prism of girth four.
        # No expansion test is inferred from this choice.
        assert length == 4
        stubs = [u for u, row in enumerate(self.adj) for _ in range(3-len(row))]
        size = len(stubs) + 100
        prism = [[self.node() for _ in range(size)] for _ in range(2)]
        free = []
        for ring in prism:
            for u, v in zip(ring, ring[1:]+ring[:1]):
                self.join(u, v)
                free.append((u, v))
        for u, v in zip(*prism):
            self.join(u, v)
            free.append((u, v))
        for z in stubs:
            near = self.ball(z, length-1)
            i = len(free)-1
            while free[i][0] in near or free[i][1] in near:
                i -= 1
                assert i >= 0
            u, v = free[i]
            free[i] = free[-1]
            free.pop()
            del self.adj[u][v], self.adj[v][u]
            mid = self.node()
            self.join(u, mid)
            self.join(mid, v)
            self.join(z, mid)
        assert all(len(row) == 3 for row in self.adj)
        assert all(not set(row).intersection(self.adj[v])
                   for row in self.adj for v in row)
        reached, todo = {0}, [0]
        while todo:
            for v in self.adj[todo.pop()]:
                if v not in reached:
                    reached.add(v)
                    todo.append(v)
        assert len(reached) == len(self.adj)
        return len(stubs)


def verify(graph, source, skip=None):
    # At nonterminals, factor common gate conditions and enumerate every
    # remaining assignment. Formal XORs keep Bob unrestricted.
    cases, max_arity, total_dep = 0, 0, 0
    leaves = defaultdict(list)
    for u, row in enumerate(graph.adj):
        if u == skip:
            continue
        signals = [s for s in row.values() if s != ZERO]
        for gate, word in signals:
            assert len(word - ONE) <= 4
            max_arity = max(max_arity, len(gate))
            total_dep += len(gate)
        if u in graph.outputs:
            (gate, word), = signals
            v = graph.outputs[u]
            assert all(len(choices) == 1 for _, choices in gate)
            addresses = {e: choices[0] for e, choices in gate}
            assert word == defect(source[v], addresses)
            leaves[v].append(gate)
            continue
        # Eliminate identical signals in pairs before expanding addresses.
        odd = [s for s, count in Counter(signals).items() if count % 2]
        if not odd:
            assert u not in graph.charge
            continue
        common = set.intersection(*(set(gate) for gate, _ in odd))
        assert not common or u not in graph.charge
        # If the common gate fails all signals vanish. Otherwise cancel it.
        reduced = [(set(gate)-common, word) for gate, word in odd]
        support = sorted({e for gate, _ in reduced for e, _ in gate})
        for values in product(ALL, repeat=len(support)):
            selection = dict(zip(support, values))
            out = total(word for gate, word in reduced
                        if all(selection[e] in choices for e, choices in gate))
            assert out == (ONE if u in graph.charge else frozenset())
            cases += 1
    for v in range(len(source)):
        gates = leaves[v]
        support = {e for gate in gates for e, _ in gate}
        assert all(len(gate) == len(support) for gate in gates)
        assert len(set(gates)) == len(gates)
        if skip is None:
            assert len(gates) == M**len(support)
        else:
            assert all(dict(gate)[e] == (0,) for gate in gates for e in range(3))
            assert len(gates) == M**(len(support)-3)
    return cases, max_arity, total_dep


def full():
    source, blocks, edges = source_k4(1)
    graph = Graph()
    starts = graph.core(blocks, edges, 4)
    n0 = len(graph.adj)
    assert sum(map(len, graph.adj)) == 4*4*(20*B - 9*M - 4)
    graph.length = 2
    for parent, block, row in starts:
        graph.deliver(parent, block, row)
    assert len(graph.adj)-n0 == 2*4*B*(2*(3*B)-1)
    stubs = graph.complete(4)
    cases, arity, dep = verify(graph, source)
    assert dep % 2 == 0 and arity == 6
    print("full V,E,ports", len(graph.adj), 3*len(graph.adj)//2, stubs,
          "local cases", cases, "arity", arity, "total dependence", dep//2)


def deep():
    # One delivery tree of depth two with a fixed top tuple.
    source = []
    block = grow((0, 1, 2), True, 2, iter(range(3, 100)), source)
    graph = Graph()
    root = graph.node()
    graph.deliver(root, block, {i: 0 for i in range(3)})
    assert len(graph.adj)-1 == 2*(3*B)**2-1
    cases, arity, _ = verify(graph, source, root)
    assert arity == 9
    print("depth two edges", len(graph.adj)-1, "leaves", len(graph.outputs),
          "local cases", cases, "arity", arity)


if __name__ == "__main__":
    source_k4(2)
    full()
    deep()
