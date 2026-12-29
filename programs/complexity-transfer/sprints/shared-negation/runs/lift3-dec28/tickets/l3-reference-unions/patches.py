"""Finite monotone gates for the cell construction. A gate holds a truth column."""
from functools import lru_cache
from itertools import combinations
from random import Random


def subsets(seq, k):
    for i in range(min(k, len(seq)) + 1):
        yield from map(frozenset, combinations(seq, i))


def components(s, near):
    rest = set(s)
    while rest:
        bag = {rest.pop()}
        while True:
            new = {v for v in rest if any((u, v) in near for u in bag)}
            if not new:
                break
            bag |= new
            rest -= new
        yield frozenset(bag)


def check(edges, cells, d, budgets):
    # Vertices are raw sockets. Each cell may contain several sockets.
    n, m = len(cells), len(edges)
    inc = [[i for i, e in enumerate(edges) if v in e] for v in range(n)]
    pos, length = [], 0
    for es in inc:
        pos.append(length)
        length += 2**len(es)
    rng = Random(88 + length)
    if length <= 16:
        size = 1 << length
        ports = [(((1 << size) - 1) // ((1 << (2 << i)) - 1))
                 * (((1 << (1 << i)) - 1) << (1 << i)) for i in range(length)]
    else:
        size = 4096
        ports = [rng.getrandbits(size) for _ in range(length)]
    top = (1 << size) - 1
    allcells = frozenset(cells)
    adj = {(cells[u], cells[v]) for edge in edges for u, v in (edge, edge[::-1])
           if cells[u] != cells[v]}
    near = {(u, u) for u in allcells}
    for _ in range(max(1, d-1)):
        near |= {(u, v) for u, i in near for j, v in adj if i == j}
    connected = [s for s in subsets(allcells, d) if s and len(list(components(s, adj))) == 1]
    cross = [(cells[u], cells[v]) for u, v in edges]

    @lru_cache(None)
    def choice(v, z):
        return ports[pos[v]+sum(((z >> e) & 1) << i for i, e in enumerate(inc[v]))]

    # Independent brute force specification of the family of exterior witnesses.
    @lru_cache(None)
    def pack(free):
        if not free:
            return {0}
        v = min(free)
        masks = set(pack(free - {v}))
        for s in connected:
            if v in s and s <= free:
                away = free - {j for i, j in near if i in s}
                mask = sum(1 << e for e, (a, b) in enumerate(cross) if a in s and b in s)
                masks |= {mask | x for x in pack(away)}
        return masks

    internal = sum(1 << e for e, (a, b) in enumerate(cross) if a == b)
    refs = [z for z in range(1 << m) if any(not z & ~(x | internal)
                                            for x in pack(allcells))]
    required = {h: 0 for h in budgets}
    feasible = 0
    for z in range(1 << m):
        col = top
        for v in range(n):
            col &= choice(v, z)
        feasible |= col
        # The closest allowed reference simply keeps the allowed active edges.
        dist = min(len({u for i, pair in enumerate(cross) if (z ^ w) >> i & 1
                        for u in pair}) for w in refs)
        for h in budgets:
            if dist <= h:
                required[h] |= col

    def build(h, guard):
        gates = 0

        def meet(seq):
            nonlocal gates
            it = iter(seq)
            a = next(it, top)
            for b in it:
                a &= b
                gates += 1
            return a

        def join(seq):
            nonlocal gates
            it = iter(seq)
            a = next(it, 0)
            for b in it:
                a |= b
                gates += 1
            return a

        @lru_cache(None)
        def option(s):
            vertices = [v for v in range(n) if cells[v] in s]
            live = [i for i, (a, b) in enumerate(cross) if a in s and b in s]
            return join(meet(choice(v, z) for v in vertices) for z in
                        (sum(1 << i for i in t) for t in subsets(live, len(live))))

        idle = {u: option(frozenset({u})) for u in allcells}

        @lru_cache(None)
        def guarded(s):
            collar = {j for i, j in near if i in s and j not in s}
            return meet([option(s)] + [idle[u] for u in collar]) if guard else option(s)

        simple = {u: join([idle[u]] + [guarded(s) for s in connected if u in s])
                  for u in allcells}
        # For the small control use every possible absorbed set as its own green set.
        # Outside the desired support, gratuitous green components may decline.
        volume = max(sum(1 for u, _ in near if u == v) for v in allcells)
        k = min(len(allcells), h * (1+d*volume))

        def trial(green):
            terms = [simple[v] for v in allcells-green]
            for s in components(green, near):
                terms.append(join((guarded(s), meet(simple[u] for u in s))))
            return meet(terms)
        z = join(trial(s) for s in subsets(allcells, k))
        return z, gates

    for h in budgets:
        ans, gates = build(h, True)
        loose, _ = build(h, False)
        assert required[h] & ~ans == 0 and ans & ~feasible == 0
        assert ans & ~loose == 0
        print("sockets", n, "cells", len(allcells), "d,h", d, h,
              "refs", len(refs), "words", size, "required", required[h].bit_count(),
              "accepted", ans.bit_count(), "gates", gates,
              "unguarded errors", (loose & ~feasible).bit_count())
        if n == 3:
            # Two forced endpoint ones and exactly one at the middle.
            portset = [pos[0]+1, pos[1]+1, pos[1]+2, pos[2]+1]
            i = sum(1 << b for b in portset)
            assert (loose >> i) & 1 and not (ans >> i) & 1


def cycle(m, a=0):
    return [(a+i, a+(i+1) % m) for i in range(m)]


if __name__ == "__main__":
    check([(0, 1), (1, 2)], [0, 1, 2], 2, [0])
    check(cycle(4), list(range(4)), 2, [0, 2])
    check(cycle(7), list(range(7)), 3, [0, 2])
    check(cycle(4) + cycle(4, 4) + [(1, 4), (3, 6)], [0]*4 + [1]*4, 2, [0])
    check(cycle(3) + cycle(3, 3) + cycle(3, 6) + [(2, 3), (5, 6)],
          [0]*3 + [1]*3 + [2]*3, 2, [0, 2])
