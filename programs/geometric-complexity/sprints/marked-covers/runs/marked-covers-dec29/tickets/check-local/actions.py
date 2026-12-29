"""Flat transports on actual ladder tetrahedra, checked on every edge."""

from itertools import combinations, permutations
from ladder import Mesh, cycle, ladder, rectangle, torus

group = list(permutations(range(5)))
index = {p: i for i, p in enumerate(group)}
mul = [[index[tuple(p[i] for i in q)] for q in group] for p in group]
inv = [r.index(0) for r in mul]
m = index[1, 0, 3, 2, 4]
q = index[1, 2, 3, 4, 0]


def pair(u, v):
    return tuple(sorted((u, v)))


def dual_cuts(tiles, holes, active):
    """Back disk. Send a mod-two cut from each active hole to the last."""
    tree = {holes[-1]: None}
    todo = [holes[-1]]
    for a, b in todo:
        for w in [(a-1, b), (a+1, b), (a, b-1), (a, b+1)]:
            if w in tiles and w not in tree:
                tree[w] = (a, b)
                if w not in holes:
                    todo.append(w)
    cuts = set()
    for hole, bit in zip(holes[:-1], active, strict=True):
        if not bit:
            continue
        x = hole
        while x != holes[-1]:
            y = tree[x]
            common = set(rectangle(*x, 1, 1)) & set(rectangle(*y, 1, 1))
            cuts.symmetric_difference_update([pair(*common)])
            x = y
    return cuts


class Decorated(Mesh):
    def __init__(self, bits):
        super().__init__()
        self.active = bits + [1 - sum(bits) % 2]
        self.label = {}
        self.pieces = []
        self.charts = None

    def put(self, u, v, g):
        assert self.label.setdefault((u, v), g) == g, (u, v, g, self.label[u, v])
        assert self.label.setdefault((v, u), inv[g]) == inv[g]

    def prism(self, low, high, centers=None):
        a = len(self.tets)
        super().prism(low, high, centers)
        self.pieces.append((low, high, centers, a, len(self.tets)))

    def diagonals(self, chart):
        if self.charts is not None:
            self.charts.append(chart)
        return super().diagonals(chart)

    def surface(self, tag, squares, period, holes=(), omit=(), seam=None, back=False):
        site, charts = super().surface(tag, squares, period, holes, omit, seam, back)
        cut = {}
        if isinstance(tag, tuple):
            active = self.active[tag[1]]
            x, y, fiber = (inv[mul[q][m]], q, 0) if active else (m, 0, m)
            # Directed cuts from the two front holes to the rear hole.
            for j in [0, 1]:
                cut[(2, j), (1, j)] = x
                cut[(4, j), (3, j)] = y
            if back:
                cut[(2, 1), (2, 2)] = x
                cut[(3, 2), (3, 1)] = y
        else:
            fiber = 0 if tag == "W" else m
            if back:
                cuts = dual_cuts(squares, [(a, b) for a, b, _ in holes], self.active)
                cut = {edge: m for edge in cuts}

        for p in sorted(squares - {(x, y) for x, y, _ in holes}):
            for u, v in cycle(rectangle(*p, 1, 1)):
                g = cut.get((u, v), inv[cut.get((v, u), 0)])
                for j in range(period):
                    self.put(site(u, j), site(v, j), g)
                    if j or p not in omit:
                        self.put(site(u, j), site(u, (j+1) % period), fiber if j+1 == period else 0)
        return site, charts

    def across(self, chart, a, b):
        # Traverse the first coordinate then the second, retaining all wraps.
        value = 0
        for i in range(a):
            value = mul[value][self.label[chart[i % 4, 0], chart[(i+1) % 4, 0]]]
        for j in range(b):
            value = mul[value][self.label[chart[a % 4, j % 4], chart[a % 4, (j+1) % 4]]]
        return value

    def join(self, start, end, word, matrix):
        self.charts = [start]
        super().join(start, end, word, matrix)
        self.charts.append(end)
        charts, self.charts = self.charts, None
        assert len(charts) == len(word)+1
        for k in reversed(range(len(word))):
            letter = word[k]
            left, right = charts[k:k+2]
            p, r = self.across(right, 4, 0), self.across(right, 0, 4)
            if letter.upper() == "X":
                r = mul[p if letter == "X" else inv[p]][r]
            else:
                p = mul[p][r if letter == "Y" else inv[r]]
            if (left[0, 0], left[1, 0]) not in self.label:
                for i, j in torus:
                    self.put(left[i, j], left[(i+1) % 4, j], p if i == 3 else 0)
                    self.put(left[i, j], left[i, (j+1) % 4], r if j == 3 else 0)
            assert (self.across(left, 4, 0), self.across(left, 0, 4)) == (p, r)
            lo, hi = (left, right) if letter.isupper() else (right, left)
            for i, j in torus:
                a, b = (i+j, j) if letter.upper() == "X" else (i, i+j)
                g = mul[inv[self.across(lo, i, j)]][self.across(hi, a, b)]
                self.put(lo[i, j], hi[a % 4, b % 4], g)

    def check_action(self):
        for low, high, centers, start, stop in self.pieces:
            if len(low) == 3:
                # Fan disk times an interval. Its meridian must die.
                for t in [low, high]:
                    assert self.label[t[0], t[1]] == 0
                    for v in t[:2]:
                        self.put(v, t[2], 0)
                self.put(low[2], high[2], self.label[low[0], high[0]])
            # Choose potentials in each prism. Check every pair of vertices
            # of every tetrahedron, including across all identified faces.
            U = {low[0]: 0, self.tets[start][0]: 0}
            for a, b in zip(low, low[1:]):
                U[b] = mul[U[a]][self.label[a, b]]
            for a, b in zip(low, high):
                U[b] = mul[U[a]][self.label[a, b]]
            if centers:
                U[centers[0]], U[centers[1]] = U[low[0]], U[high[0]]
            for t in self.tets[start:stop]:
                for a, b in combinations(t, 2):
                    self.put(a, b, mul[inv[U[a]]][U[b]])

        nodes = sorted(p for p in self.marks if isinstance(p[0], int))
        target = dict(zip(nodes, self.active[:-1], strict=True))
        for key, mark in self.marks.items():
            expected = target[key] if key in target else target[key[0]] ^ target[key[1]]
            value = 0
            for e in cycle(mark):
                value = mul[value][self.label[e]]
            assert sum(i != v for i, v in enumerate(group[value])) == 4*expected

        # Orbit of a lifted vertex, including its five return sheets.
        actual = {pair(u, v) for t in self.tets for u, v in combinations(t, 2)}
        assert 2*len(actual) == len(self.label)
        assert all(e in self.label for e in actual)
        nbr = {}
        for (a, b), g in self.label.items():
            nbr.setdefault(a, []).append((b, group[g]))
        root = next(iter(nbr))
        todo = [(root, 0)]
        seen = set(todo)
        for a, i in todo:
            for b, g in nbr[a]:
                x = b, g.index(i)  # right action by the inverse permutation
                if x not in seen:
                    todo.append(x)
                    seen.add(x)
        assert len(seen) == 5*len(nbr)
        assert len(nbr) == len({v for t in self.tets for v in t})


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for width in (0, 1, 3):
        n = 2*(width+1)
        trials = range(1 << n) if width < 3 else (0, 85, 137, 255)
        for mask in trials:
            ladder(width, Decorated([(mask >> i) & 1 for i in range(n)])).check_action()
        print("width", width, "connected actions and simultaneous readings", len(trials), flush=True)
