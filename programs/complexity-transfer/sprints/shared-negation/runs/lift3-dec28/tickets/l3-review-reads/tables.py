"""Check actual raw tuples, common edge tables and exterior padding.

The finite graph is a four-regular control, separate from the asymptotic
ordered host. Attach a relay on every edge of two overlapping partitions.
"""
from itertools import permutations


BLOCKS = ((0, 1, 2, 3), (4, 5, 6, 7), (8, 9, 10, 11),
          (0, 1, 2, 4), (3, 5, 8, 9), (6, 7, 10, 11))


def mask(indices):
    return sum(1 << i for i in indices)


def dot(a, b):
    return (a & b).bit_count() % 2


class Graph:
    def __init__(self):
        self.inc = []
        self.allowed = []
        self.edges = []
        self.sources = []
        self.destinations = []

        def vertex(options):
            v = len(self.inc)
            self.inc.append([])
            self.allowed.append(options)
            return v

        def edge(u, v, src=0, dst=0):
            self.inc[u].append(len(self.edges))
            self.inc[v].append(len(self.edges))
            self.edges.append((u, v))
            self.sources.append(src)
            self.destinations.append(dst)

        def link(u, v, src, dst):
            relay = vertex((0, 3))
            edge(u, relay, src, dst)
            edge(relay, v, src, dst)

        self.info = [vertex(()) for _ in BLOCKS]
        self.parity = [vertex(()) for _ in range(12)]
        sums = [vertex((0, 3, 5, 6)) for _ in self.parity]
        for e, group in enumerate(BLOCKS):
            root = vertex((0, 7))
            link(self.info[e], root, 1 << e, mask(group))
            for half in (group[:2], group[2:]):
                branch = vertex((0, 7))
                link(root, branch, 1 << e, mask(half))
                for i in half:
                    link(branch, sums[i], 1 << e, 1 << i)
        for i, out in enumerate(self.parity):
            inputs = mask(e for e, row in enumerate(BLOCKS) if i in row)
            assert inputs.bit_count() == 2
            link(sums[i], out, inputs, 1 << i)

        self.start = len(self.inc)
        loose = [u for u, es in enumerate(self.inc) for _ in range(4-len(es))]
        s = len(loose)
        # Exterior cycle with antipodal chords. Complete its unused sockets
        # in pairs, so every auxiliary vertex also has degree four.
        ring = [vertex((0,)) for _ in range(7*s)]
        for i, u in enumerate(ring):
            edge(u, ring[(i+1) % len(ring)])
        for i in range(len(ring)//2):
            edge(ring[i], ring[i+len(ring)//2])
        for i, u in enumerate(loose):
            edge(u, ring[i])
        for i in range(s, 4*s):
            edge(ring[i], ring[i+3*s])
        self.v = len(self.inc)
        assert all(len(es) == 4 for es in self.inc)
        assert all(u != v for u, v in self.edges)
        assert len(set(map(frozenset, self.edges))) == 2*self.v
        self.root = ring[0]
        self.parent, self.order = {self.root: None}, [self.root]
        for u in self.order:
            for f in self.inc[u]:
                a, b = self.edges[f]
                v = a ^ b ^ u
                if v not in self.parent:
                    self.parent[v] = (u, f)
                    self.order.append(v)
        assert len(self.order) == self.v

    def positive(self, x, w):
        rows = self.allowed.copy()
        for u in self.info + self.parity:
            rows[u] = (dot(x, self.sources[self.inc[u][0]]),)
        self.pad(rows, w)
        for u, edges in enumerate(self.inc):
            value = sum(dot(x, self.sources[f]) << j for j, f in enumerate(edges))
            assert value in rows[u]
        return rows

    def pad(self, rows, weight):
        todo = weight - sum(map(len, rows))
        assert todo >= 0
        for u in range(self.start, self.v):
            add = min(16-len(rows[u]), todo)
            rows[u] = tuple(range(len(rows[u])+add))
            todo -= add
        assert todo == 0 and sum(map(len, rows)) == weight

    def negative(self, rows, selected):
        slope = [dot(selected, d) for d in self.destinations]
        need = [sum(slope[f] * (rows[u][0] >> j & 1)
                    for j, f in enumerate(edges)) % 2
                for u, edges in enumerate(self.inc)]
        assert sum(need) % 2 == 1
        need[self.root] ^= 1
        offset = [0]*len(self.edges)
        for u in reversed(self.order[1:]):
            parent, f = self.parent[u]
            offset[f] = need[u]
            need[parent] ^= need[u]
        assert need[self.root] == 0
        table = [(p, p ^ s) for p, s in zip(offset, slope)]
        # Check every actual entry against one table pair per physical edge.
        for u, (a, b, c, d) in enumerate(self.inc):
            for z in rows[u]:
                value = (table[a][z & 1] ^ table[b][z >> 1 & 1]
                         ^ table[c][z >> 2 & 1] ^ table[d][z >> 3 & 1])
                assert value == int(u == self.root)


def check():
    graph = Graph()
    v = graph.v
    weights = ((4*v, 10), (12*v-10, 10), (4*v, 10250),
               (12*v-10250, 10250), (4*v, 8*v))
    single = mixed = overlap = 0
    for x in range(1 << len(BLOCKS)):
        w, gap = weights[x % len(weights)]
        left = graph.positive(x, w)
        i = x % 12
        bad = left.copy()
        out = graph.parity[i]
        bad[out] = (1 ^ left[out][0],)
        graph.negative(bad, 1 << i)
        single += 1
    for e, group in enumerate(BLOCKS):
        for i, j in permutations(group, 2):
            for q in range(3*(e//3), 3*(e//3)+3):
                if q == e:
                    continue
                w, gap = weights[mixed % len(weights)]
                x = (19*mixed+13) % (1 << len(BLOCKS))
                y = x ^ (1 << e) ^ (1 << q)
                left, right = graph.positive(x, w), graph.positive(y, w)
                # Take the largest possible hybrid, independent of which
                # extra leaves the spliced proof actually demands.
                rows = [a if a == b else (0, 1) for a, b in zip(left, right)]
                u, vj = graph.parity[i], graph.parity[j]
                rows[u], rows[vj] = left[u], right[vj]
                assert rows[graph.info[e]] == (0, 1)
                assert sum(map(len, rows)) == w+8
                graph.pad(rows, w+gap)
                assert all(set(a) <= set(b) for a, b in
                           zip(left[graph.start:], rows[graph.start:]))
                graph.negative(rows, (1 << i) | (1 << j))
                overlap += sum(i in b and j in b for b in BLOCKS) == 2
                mixed += 1
    assert 0 < overlap < mixed
    print("vertices, ports, single flips, hybrids, two cancellations",
          v, 16*v, single, mixed, overlap)


if __name__ == '__main__':
    check()
