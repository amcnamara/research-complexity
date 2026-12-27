"""Incidence, address and charge tests on shared endpoints. Python 3.12+."""
from collections import defaultdict
from functools import reduce
from itertools import product
from operator import xor
from random import Random

# K_{3,3} with one edge subdivided at 6.
EDGES = [(x, y) for x in range(3) for y in range(3, 6) if (x, y) != (0, 3)]
EDGES += [(0, 6), (6, 3)]
INC = [[e for e, a in enumerate(EDGES) if w in a] for w in range(7)]
PORTS = [(w, sum(bit << e for bit, e in zip(bits, es)))
         for w, es in enumerate(INC) for bits in product((0, 1), repeat=len(es))]
STARS = [sum(1 << e for e in es) for es in INC]
assert len(PORTS) == 52
J = 2


def parity(xs):
    return reduce(xor, xs, 0)


class Graph:
    def __init__(self):
        self.adj, self.pairs, self.label = [], [], []

    def new(self):
        self.adj.append({})
        return len(self.adj)-1

    def edge(self, v, w, label=None):
        assert v != w and w not in self.adj[v]
        e = len(self.pairs)
        self.adj[v][w] = self.adj[w][v] = e
        self.pairs.append((v, w))
        self.label.append(label)
        return e

    def boundary(self, x):
        # Apply incidence to a bit set of edges.
        ans = 0
        while x:
            low = x & -x
            v, w = self.pairs[low.bit_length()-1]
            ans ^= (1 << v) | (1 << w)
            x ^= low
        return ans

    def solve(self, wanted):
        # One integer per vertex stores a formal affine form.
        children, parent = [0], {0: None}
        for v in children:
            for w, e in self.adj[v].items():
                if w not in parent:
                    parent[w] = v, e
                    children.append(w)
        assert len(children) == len(self.adj)
        remaining = list(wanted)
        mask = [0] * len(self.pairs)
        for w in reversed(children[1:]):
            v, e = parent[w]
            mask[e] = remaining[w]
            remaining[v] ^= mask[e]
        assert not remaining[0]
        for v, star in enumerate(self.adj):
            assert parity(mask[e] for e in star.values()) == wanted[v]
        return mask


def run(leaves):
    graph, rng = Graph(), Random(991 + leaves)
    centers, special, cells = {}, {}, {}
    arms = defaultdict(list)
    for j in range(J):
        # The ordinary and special permutations differ between alternatives.
        labels = list(range(leaves, leaves * (1 + 2*len(EDGES))))
        rng.shuffle(labels)
        for i in range(leaves):
            special[j, i] = (i+j) % leaves
            for e, h in product(range(len(EDGES)), range(2)):
                cells[j, i, e, h] = labels.pop()
            for w, bits in PORTS:
                c = graph.new()
                centers[c] = j, i, w, bits
                groups = [cells[j, i, e, bits >> e & 1] for e in INC[w]]
                if w == 6:
                    groups.append(special[j, i])
                assert len(set(groups)) == 3
                for g in groups:
                    arms[g].append(c)
        assert not labels

    # Exactly two direct arms end at every region vertex. The final edge of
    # each cycle and all edges at completion vertices are unused.
    root, marked = {}, set()
    lift = defaultdict(int)
    for g, ends in arms.items():
        assert len(ends) % 2 == 0
        rng.shuffle(ends)
        path = [graph.new() for _ in range(len(ends)//2)]
        root[g] = path[0]
        if g < leaves:
            marked.add(path[0])
        route = 0
        for p, x in enumerate(path):
            if p:
                route ^= 1 << graph.edge(path[p-1], x, g)
            for c in ends[2*p:2*p+2]:
                lift[c] ^= route ^ (1 << graph.edge(c, x, g))
        graph.edge(path[-1], path[0])

    completion = [graph.new() for _ in range(len(centers)//2)]
    for i, v in enumerate(completion):
        graph.edge(v, completion[i-1])
        graph.edge(v, i)
        graph.edge(v, i + len(completion))
    n = len(graph.adj)
    assert all(len(star) == 4 for star in graph.adj)
    assert all(v not in centers or w not in centers for v, w in graph.pairs)
    assert len(graph.pairs) == 2*n

    # Rows for different leaves occupy disjoint edges in one alternative.
    # Check each leaf exhaustively. XOR combines them without collisions.
    rows = 0
    for j in range(J):
        used = 0
        for i in range(leaves):
            block = [(c, w, bits) for c, (a, b, w, bits) in centers.items()
                     if (a, b) == (j, i)]
            support = 0
            for c, _, _ in block:
                support |= lift[c]
            assert not (support & used)
            used |= support
            for word in range(1 << len(EDGES)):
                selected = [c for c, w, bits in block if word & STARS[w] == bits]
                assert len(selected) == 7
                x = parity(lift[c] for c in selected)
                want = (1 << root[special[j, i]]) | sum(1 << c for c in selected)
                assert graph.boundary(x) == want
                rows += 1

    # Bit 0 is one, bits 1 through n-1 are charge variables. Vertex 0 is
    # a center, carrying the parity correction. Higher bits are table cells.
    charge = [1 << i for i in range(n)]
    charge[0] = parity(charge)
    assert parity(charge) == 1
    checks = 0
    for j, bad in product(range(J), range(leaves)):
        target = root[special[j, bad]]
        delta = charge.copy()
        delta[target] ^= 1
        mask = graph.solve(delta)
        slopes = defaultdict(int)
        slopes[special[j, bad]] = 1
        for e, h in product(range(len(EDGES)), range(2)):
            slopes[cells[j, bad, e, h]] = 1 << (n + 2*e + h)
        for coins in range(1 << J):
            flip = {e for c, (a, *_) in centers.items() if coins >> a & 1
                    for e in graph.adj[c].values()}
            table = [[mask[e] ^ (slopes[g] if (x ^ (e in flip)) else 0)
                      for x in (0, 1)] for e, g in enumerate(graph.label)]
            for v, star in enumerate(graph.adj):
                edges = list(star.values())
                shift = sum((e in flip) << h for h, e in enumerate(edges))
                if v in centers:
                    assert graph.label[edges[-1]] is None and shift in (0, 15)
                    a, i, w, bits = centers[v]
                    allowed = [0, 8, 7] if a == j else [0, 8]
                else:
                    unused = sum((graph.label[e] is None) << h for h, e in enumerate(edges))
                    allowed = [t for t in range(16) if not t & unused
                               and t.bit_count() % 2 == (v in marked)]
                for t in allowed:
                    # Variable ports reproduce exactly the source defect on
                    # the witnessing leaf and vanish on all other live leaves.
                    defect = charge[v] ^ parity(table[e][(t ^ shift) >> h & 1]
                                                for h, e in enumerate(edges))
                    expected = 0
                    if v in centers and t == 7 and i == bad:
                        expected = int(w == 6)
                        for e in INC[w]:
                            expected ^= 1 << (n + 2*e + (bits >> e & 1))
                    assert defect == expected
                    checks += 1
    print("leaves", leaves, "vertices", n, "shared endpoints", sum(map(len, arms.values()))//2,
          "rows", rows, "port identities", checks)


if __name__ == "__main__":
    for length in (1, 2, 3):
        run(length)
