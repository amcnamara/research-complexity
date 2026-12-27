"""Finite checks of the connected unused edges construction in girth.md.
These small examples deliberately include short cycles and are not the
asymptotic high-girth hosts. Only the Python standard library is needed.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random


def edge(a, b):
    assert a != b
    return min(a, b), max(a, b)


def segments(path):
    return [edge(a, b) for a, b in zip(path, path[1:])]


def check_graph(n, edges, degree):
    assert len(edges) == len(set(edges)) == n*degree//2
    count = Counter(w for e in edges for w in e)
    assert set(count) == set(range(n)) and set(count.values()) == {degree}


def components(n, edges):
    adj = [[] for _ in range(n)]
    for i, j in edges:
        adj[i].append(j)
        adj[j].append(i)
    seen = set()
    parts = []
    for x in range(n):
        if x in seen:
            continue
        queue = [x]
        seen.add(x)
        for a in queue:
            for b in adj[a]:
                if b not in seen:
                    queue.append(b)
                    seen.add(b)
        parts.append(frozenset(queue))
    return parts


class Master:
    def fresh(self, count):
        self.n += count
        return list(range(self.n-count, self.n))

    def __init__(self, L):
        self.n = 0
        self.L = L
        self.guest = list(combinations(range(4), 2))
        self.hubs = [self.fresh(L) for _ in range(4)]
        self.rings, self.stems, self.tracks = {}, {}, {}
        self.edges = []
        attach = []
        for a, b in self.guest:
            for i, j in [(a, b), (b, a)]:
                ring = self.fresh(2*(L+2))
                self.rings[i, j] = ring
                self.edges.extend(segments(ring + ring[:1]))
                attach.extend(ring[1::2])
                for h in range(L):
                    mid = self.fresh(1)[0]
                    attach.append(mid)
                    self.stems[i, j, h] = mid
                    self.edges.extend(segments([self.hubs[i][h], mid, ring[2*h]]))
            for t in range(2):
                mid = self.fresh(1)[0]
                attach.append(mid)
                self.tracks[a, b, t] = mid
                self.edges.extend(segments([self.rings[a, b][2*(L+t)], mid,
                                            self.rings[b, a][2*(L+t)]]))
        reserve = self.fresh(len(attach))
        self.base = reserve[0]
        self.edges.extend(segments(reserve + reserve[:1]))
        self.edges.extend(edge(a, b) for a, b in zip(attach, reserve))
        assert self.n == (16*L + 24)*4
        check_graph(self.n, self.edges, 3)
        self.edges = set(self.edges)

    def arm(self, i, j, h, t, sign):
        ring = self.rings[i, j]
        pos = 2*h
        out = [self.hubs[i][h], self.stems[i, j, h], ring[pos]]
        while pos != 2*(self.L+t):
            pos = (pos + sign) % len(ring)
            out.append(ring[pos])
        return out

    def trial(self, picks, tracks, signs):
        selected = {row[p] for p, row in zip(picks, self.hubs)}
        routes = {}
        inside, used = set(), set()
        for j, (a, b) in enumerate(self.guest):
            t = tracks[j]
            path = (self.arm(a, b, picks[a], t, signs[2*j])
                    + [self.tracks[a, b, t]]
                    + self.arm(b, a, picks[b], t, signs[2*j+1])[::-1])
            assert len(set(path)) == len(path)
            assert not set(path[1:-1]) & (selected | inside)
            inside.update(path[1:-1])
            part = set(segments(path))
            assert part <= self.edges and not (used & part)
            routes[j] = part
            used.update(part)
        parts = components(self.n, self.edges - used)
        big = next(p for p in parts if self.base in p)
        assert set(range(self.n))-big == selected
        assert len(parts) == 1+len(selected)
        return routes, selected


class Physical:
    def __init__(self, M, rng):
        self.M = M
        self.n = M.n
        self.paths = {}
        self.path_edges = set()
        self.outside = set()
        self.interior = {}
        # Pair hubs across adjacent clusters, realizing the two-leaf event.
        for row1, row2 in [(0, 1), (2, 3)]:
            self.outside.update(edge(a, b) for a, b in zip(M.hubs[row1], M.hubs[row2]))
        rest = list(range(M.L*4, M.n))
        self.outside.update(edge(a, b) for a, b in zip(rest[::2], rest[1::2]))
        # Realize cyclic components meeting 1, 2 and 3 master segments.
        # Vary lengths and put five internal points on each short segment.
        for e in sorted(M.edges):
            a, b = e
            order = rng.choice((5, 5, 5, 10))
            path = [a] + list(range(self.n, self.n+order)) + [b]
            self.n += order
            self.paths[e] = path
            self.path_edges.update(segments(path))
            for u in path[1:-1]:
                self.interior[u] = e
        pool = list(sorted(M.edges))
        rng.shuffle(pool)
        while pool:
            k = min(rng.choice((1, 2, 3)), len(pool))
            group = [self.paths[pool.pop()][1:-1] for _ in range(k)]
            # Jump by two at each visit within one segment.
            cycle = []
            for row in group:
                cycle += row[::2] + row[1::2]
            self.outside.update(segments(cycle + cycle[:1]))
        check_graph(self.n, list(self.path_edges)+list(self.outside), 4)
        self.fixed = set(components(self.n, self.outside))

    def trial(self, routes, selected, cutoff, stats):
        lost = {j for j, route in routes.items()
                if any(len(self.paths[e])-1 > cutoff for e in route)}
        used = {}
        for j, route in routes.items():
            if j not in lost:
                for e in route:
                    for f in segments(self.paths[e]):
                        assert f not in used
                        used[f] = j
        all_edges = self.path_edges | self.outside
        parts = components(self.n, all_edges - used.keys())
        main = next(p for p in parts if self.M.base in p)
        for C in parts:
            if C is main:
                continue
            assert C in self.fixed
            if any(w < self.M.n for w in C):
                assert len(C) == 2 and C <= selected
                stats["selected pairs"] += 1
            else:
                E = {self.interior[w] for w in C}
                # Add every span from first to last hit. Check the exact excess.
                extra = set()
                for e in E:
                    path = self.paths[e]
                    assert len(path)-1 <= cutoff
                    assert all(f in used for f in segments(path))
                    hits = [i for i, w in enumerate(path) if w in C]
                    extra.update(segments(path[min(hits):max(hits)+1]))
                assert not (extra & self.outside)
                w = len(C | {u for e in extra for u in e})
                assert len(C)+len(extra)-w == len(C)-len(E)
                stats[f"cycles on {len(E)} segments"] += 1
        # A physical crossing from each such component to the reserve
        # exists here. More generally a tree of components suffices.
        index = {v: i for i, C in enumerate(parts) for v in C}
        adj = defaultdict(list)
        for (u, v), j in used.items():
            adj[index[u]].append((index[v], j))
            adj[index[v]].append((index[u], j))
        queue = [index[self.M.base]]
        reached = set(queue)
        repair = set()
        for a in queue:
            for b, j in adj[a]:
                if b not in reached:
                    reached.add(b)
                    queue.append(b)
                    repair.add(j)
        assert len(reached) == len(parts) and len(repair) < len(parts)
        kept = {e for e, j in used.items() if j not in repair}
        assert len(components(self.n, all_edges-kept)) == 1
        stats["trials"] += 1


def main():
    rng = Random(271226)
    for L in (2, 3, 5):
        M = Master(L)
        G = Physical(M, rng)
        stats = Counter()
        for i, j in M.rings:
            for h, t in product(range(L), range(2)):
                arcs = [set(segments(M.arm(i, j, h, t, s)[2:])) for s in (-1, 1)]
                assert not arcs[0] & arcs[1] and len(arcs[0] | arcs[1]) == 2*(L+2)
        # All hub assignments, with seeded choices on independent switches.
        for picks in product(range(L), repeat=4):
            routes, selected = M.trial(picks, rng.choices(range(2), k=6),
                                       rng.choices((-1, 1), k=12))
            G.trial(routes, selected, 11, stats)
        assert stats["selected pairs"] == 2*L**3
        for i in range(64):
            routes, selected = M.trial(rng.choices(range(L), k=4),
                                       rng.choices(range(2), k=6),
                                       rng.choices((-1, 1), k=12))
            G.trial(routes, selected, 6 if i % 2 else 11, stats)
        print(f"L={L} M={M.n} physical={G.n}", dict(stats))


if __name__ == "__main__":
    main()
