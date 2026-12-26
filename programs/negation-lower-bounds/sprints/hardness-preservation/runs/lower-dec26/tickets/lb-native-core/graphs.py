"""Finite certificates for lift.md and defect.md. Python standard library.

Each source is a tiny specified board. In the large graph check the exhibited
matching and vertex cover directly. There is no optimization on the lift.
"""
from collections import Counter
from itertools import combinations, permutations


def bits(x):
    return [i for i in range(x.bit_length()) if x >> i & 1]


def tiny_tables(n, board):
    # Truth tables only up to side four. Every partial assignment on distinct
    # rows and distinct columns is contained in some permutation.
    assert 1 <= n <= 4
    diagonals = [[i for i, (u, v) in enumerate(board) if p[u] == v]
                 for p in permutations(range(n))]
    covers = sorted(range(1 << (2*n)), key=int.bit_count)
    covered = {c: sum(1 << i for i, (u, v) in enumerate(board)
                      if c >> (2*u) & 1 or c >> (2*v+1) & 1)
               for c in covers}

    def check(x):
        match = max(([e for e in line if x >> e & 1] for line in diagonals), key=len)
        cover = next(c for c in covers if not x & ~covered[c])
        assert len(match) == cover.bit_count()
        return match, bits(cover)
    return check


def label_moves(m):
    assert 1 <= m <= 16
    maps = [[(i+j) % m for i in range(m)] for j in range(8)]
    for mask in range(1, 1 << m):
        s = mask.bit_count()
        if 2*s <= m:
            outward = sum(not (mask >> p[i] & 1) for i in bits(mask) for p in maps)
            assert 2*outward >= s
    return maps


class Lift:
    def __init__(self, h, board, moves, splice):
        m = self.m = len(board)
        self.h = h
        self.board = board
        self.H = 60*m+3*h
        self.fixed, self.off, self.opts, self.data = [], [], [], []
        self.cycle_match, self.protect = [], set()
        self.a_cols, self.b_rows = set(), set()
        cycle = 29*m
        for k in range(cycle):
            j = (k+1) % cycle if splice else k//29*29 + (k+1) % 29
            for start in (0, cycle):
                u, v = 2*(k+start), 2*(j+start)
                self.cycle_match.append((u, u+1))
                self.fixed += [(u, u+1), (v, u+1)]
            self.protect.update((2*k, 2*(cycle+k)+1))
            self.a_cols.add(2*k+1)
            self.b_rows.add(2*(cycle+k))
        slots = []
        for i in range(m):
            for k in range(29):
                rank = 29*i+k
                a, b = 2*rank, 2*(rank+cycle)+1
                self.off.append((b-1, a+1))
                if k < 2:
                    self.fixed.append((a, b))
                elif k < 10:
                    self.fixed.append((a, 2*(cycle+29*moves[k-2][i]+k)+1))
                elif k < 14:
                    slots.append((a, b))
                else:
                    self.opts.append((a, b))
        self.paths = {}
        next_vertex = [4*cycle, 4*cycle+1]
        ends = [[], []]
        attach = [[], []]
        ports = {}
        for u in range(2*h):
            side = u % 2
            incident = [i for i, pair in enumerate(board) if pair[side] == u//2]
            path = []
            for k in range(2*len(incident)+3):
                color = (side+k) % 2
                path.append(next_vertex[color])
                next_vertex[color] += 2
            self.paths[u] = path
            self.fixed.extend(zip(path, path[1:]))
            ends[side].extend((path[0], path[-1]))
            attach[side].extend((path[0], path[-1]))
            attach[1-side].extend(path[1::2])
            for e, v in zip(incident, path[2:-1:2], strict=True):
                ports[e, side] = v
        for e in range(m):
            self.data.append((ports[e, 0], ports[e, 1]))
        self.off.extend(zip(*ends, strict=True))
        assert len(attach[0]) == len(attach[1]) == m+3*h
        for i, (a, b) in enumerate(slots):
            if i < m+3*h:
                self.fixed += [(a, attach[1][i]), (attach[0][i], b)]
            else:
                self.off.append((a, b))
        assert next_vertex == [2*self.H, 2*self.H+1]
        host = self.fixed + self.opts + self.data + self.off
        assert len({tuple(sorted(e)) for e in host}) == len(host) == 3*self.H
        assert all((u ^ v) & 1 for u, v in host)
        assert set(Counter(v for e in host for v in e).values()) == {3}
        assert len(self.fixed) == 132*m+10*h and len(self.opts) == 15*m
        self.base = self.adj(self.fixed)
        assert all(2 <= len(n) <= 3 for n in self.base)
        for v in range(2*self.H):
            self.connected_without(v)

    def adj(self, edges):
        adj = [[] for _ in range(2*self.H)]
        for i, j in edges:
            adj[i].append(j)
            adj[j].append(i)
        return adj

    def connected_without(self, removed):
        stack = [int(removed == 0)]
        seen = {removed, stack[0]}
        while stack:
            for v in self.base[stack.pop()]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        assert len(seen) == 2*self.H

    def check(self, x, source_match, source_cover, splice, offset):
        m, h, H = self.m, self.h, self.H
        amount = 8*m-3*h-x.bit_count()+offset
        assert 3*m <= amount <= 9*m
        edges = self.fixed + self.opts[:amount] + [self.data[i] for i in bits(x)]
        adj = self.adj(edges)
        assert len(edges) == 7*H//3 + offset
        for side in range(2):
            assert Counter(map(len, adj[side::2])) == {2: 2*H//3-offset, 3: H//3+offset}
        # Match used ports to each other and cover their remaining paths.
        match = self.cycle_match + [self.data[i] for i in source_match]
        used = {v for e in match for v in e}
        # Cover all cycle contacts using A rows and B columns. On each path,
        # take all links, switching to all ports at old cover vertices.
        cover = self.protect.copy()
        for v, path in self.paths.items():
            chosen = [i for i, w in enumerate(path) if w in used]
            assert len(chosen) <= 1
            i = chosen[0] if chosen else 0
            assert not i % 2
            for part in (path[:i], path[i+1:]):
                match.extend(zip(part[::2], part[1::2], strict=True))
            cover.update(path[::2] if v in source_cover else path[1::2])
        mate = {}
        for i, j in match:
            assert i not in mate and j not in mate and j in adj[i]
            mate[i], mate[j] = j, i
        assert all(i in cover or j in cover for i, j in edges)
        assert len(match) == len(cover) == H-h+len(source_match)
        if splice and offset == 0:
            # All old Hall sets on both shores. Check the inclusion-preserving
            # lift and the exact deficit by counting physical neighbors.
            for side, forced in enumerate((self.b_rows, self.a_cols)):
                port_of = {p: u for u in range(side, 2*h, 2)
                           for p in self.paths[u][::2]}
                for mask in range(1 << h):
                    T = {2*i+side for i in bits(mask)}
                    neighbors = {self.board[e][1-side] for e in bits(x)
                                 if self.board[e][side]*2+side in T}
                    S = forced | {p for p, u in port_of.items() if u in T}
                    for v in neighbors:
                        S.update(self.paths[2*v+1-side][1::2])
                    assert {u for u in range(side, 2*h, 2)
                            if set(self.paths[u][::2]) <= S} == T
                    assert len(S)-len({j for i in S for j in adj[i]}) == len(T)-len(neighbors)
        if splice and len(match) == H-1:
            # With one missing pair every deficient set must contain the
            # alternating closure of the unmatched vertex on its shore.
            for side, forced in enumerate((self.b_rows, self.a_cols)):
                root, = (v for v in range(side, 2*H, 2) if v not in mate)
                reached = {root}
                todo = [root]
                while todo:
                    for j in adj[todo.pop()]:
                        if mate[j] not in reached:
                            reached.add(mate[j])
                            todo.append(mate[j])
                assert forced <= reached and 29*m <= len(reached) <= H-29*m+1
                assert len({v for i in reached for v in adj[i]}) == len(reached)-1
            return 2
        return 0


def run():
    cases = cuts = removed = sets = 0
    examples = [(h, [(u, v) for u in range(h) for v in range(h)]) for h in range(1, 5)]
    examples += [(3, [(0, 0), (0, 1), (1, 0)]), (3, [(i, i) for i in range(3)]),
                 (4, [(0, i) for i in range(4)] + [(i, 0) for i in range(1, 4)])]
    histogram = Counter()
    for h, board in examples:
        m = len(board)
        moves = label_moves(m)
        table = tiny_tables(h, board)
        words = range(1 << m) if m <= 9 else [0, 1, 15, 65535, 4095, 32768, 43690, 33825]
        for splice in (False, True):
            instance = Lift(h, board, moves, splice)
            removed += 2*instance.H
            for x in words:
                match, cover = table(x)
                histogram[h-len(match)] += 1
                if splice:
                    sets += 2*(1 << h)
                for offset in (0, 1, m):
                    cuts += instance.check(x, match, cover, splice, offset)
                    cases += 1
    print("hosts", 2*len(examples), "single vertex deletions", removed)
    print("source cases by deficiency", sorted(histogram.items()))
    print("matching-cover certificates", cases, "Hall closures", cuts, "projected sets", sets)


if __name__ == "__main__":
    run()
