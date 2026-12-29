"""Check all mutual pairs by factoring the decoded equations."""
from itertools import product
from random import Random
from instances import Layout, ZERO, complete, value


def clocks(layout, records):
    # A coordinate is labelled by the word it belongs to, 0 tail or 1 head.
    leader = {}

    def root(key):
        while key in leader:
            key = leader[key]
        return key

    def merge(u, v):
        u, v = root(u), root(v)
        if u != v:
            leader[u] = v

    pins, gates = [], []
    for side in range(2):
        for a in range(1, layout.C+1):
            args, t = records[side, a]
            out = 1-side, a
            assert all(j <= layout.C for j in args)
            if not args:
                pins.append((out, t[0]))
            elif len(args) == 1:
                assert t == (0, 1)
                merge(out, (side, args[0]))
            else:
                assert t == (0, 0, 0, 1)
                gates.append((out, (side, args[0]), (side, args[1])))
    keys = list(product(range(2), range(1, layout.C+1)))
    pinned = {root(a): v for a, v in pins}
    assert all(pinned[root(a)] == v for a, v in pins)
    free = sorted({root(a) for a in keys} - pinned.keys())
    assert len(free) == layout.L-1
    gates = [tuple(root(x) for x in gate) for gate in gates]
    times = {}
    for values in product(range(2), repeat=len(free)):
        state = pinned | dict(zip(free, values))
        if any(state[a] != state[b]*state[c] for a, b, c in gates):
            continue
        words = [{a: state[root((s, a))] for a in range(1, layout.C+1)} for s in range(2)]
        u = sum(words[0][layer[0]] for layer in layout.clock.values())
        assert u not in times
        for side, w in enumerate(words):
            assert all(w[a] == (i <= u+side)
                       for i, line in layout.clock.items() for a in line)
        times[u] = words
    assert set(times) == set(range(layout.L))
    return times


def guard_cases(layout, records):
    # The predicate uses data or pool only. Tabulate all other local equations.
    patterns = set()
    for i in range(layout.n):
        s, t = layout.x(i)+1, layout.x(i)+2
        assert all((j-layout.C-1) % 3 == 0 and layout.C < j <= layout.C+3*layout.n
                   or 8*layout.n <= j < 16*layout.n for j in records[0, s][0])
        patterns.add(tuple((tuple(j-s for j in args), table) for args, table in
                           (records[0, t], records[1, s], records[1, t])))
    for ft, gs, gt in patterns:
        assert set(ft[0]+gs[0]+gt[0]) <= {0, 1}
        ok = []
        for f, a, b, c, d in product(range(2), repeat=5):
            x, y = (a, b), (c, d)
            if (c == f and d == value(ft, x.__getitem__) and a == value(gs, y.__getitem__)
                    and b == value(gt, y.__getitem__)):
                ok.append((f, a, b, c, d))
        assert ok == [(0, 0, 0, 0, 0)]


def check(layout, records, times, live, end):
    guard_cases(layout, records)
    assert all(not value(r, lambda _: 0) for (s, _), r in records.items() if s == 1)
    assert all(not args for (s, i), (args, _) in records.items()
               if i > layout.C+3*layout.n)
    # Pool, filler and padding have both outputs identically zero.
    edges = {}
    for u, clock in times.items():
        words = [dict(w) for w in clock]
        todo = [(side, layout.x(i)) for side in (0, 1) for i in range(layout.n)]
        while todo:
            remaining = []
            for side, j in todo:
                r = records[side, j]
                if all(i in words[side] or i > layout.C+3*layout.n for i in r[0]):
                    words[1-side][j] = value(r, lambda i: words[side].get(i, 0))
                else:
                    remaining.append((side, j))
            assert len(remaining) < len(todo)
            todo = remaining
        for side, word in enumerate(words):
            assert all(word[layout.x(i)] == (live.get(layout.x(i), layout.L+1) <= u+side)
                       for i in range(layout.n))
        if any(value(records[0, layout.x(i)+1], lambda j: words[0].get(j, 0))
               for i in range(layout.n)):
            continue
        for (side, j), r in records.items():
            assert value(r, lambda i: words[side].get(i, 0)) == words[1-side].get(j, 0)
        edges[u] = [frozenset(i for i in w if w[i]) for w in words]
    assert set(edges) == set(range(end))
    assert not edges[0][0] and edges[0][1]
    assert all(edges[u][1] == edges[u+1][0] for u in range(end-1))
    assert len({a for a, _ in edges.values()} | {edges[end-1][1]}) == end+1
    assert (1 in edges[end-1][1]) == (end == layout.L)


def compare(layout, live, long, short, printing):
    decode = layout.printed if printing else layout.records
    a, b = decode(long), decode(short)
    assert a.keys() == b.keys()
    assert all((len(r[0]), r[1]) == (len(b[i][0]), b[i][1]) for i, r in a.items())
    diff = [key for key in a if a[key] != b[key]]
    assert len(diff) == 1
    assert diff[0] in {layout.target(2, i) for i in range(layout.n)}
    times = clocks(layout, a)
    for records, end in [(a, layout.L), (b, layout.k+1)]:
        bit = 8*layout.n
        flags = [bool(records[layout.target(2, i)][0][0] & bit) for i in range(layout.n)]
        assert sum(flags) == layout.n - (end != layout.L)
        active = {layout.x(i) for i in range(layout.n)
                  if not records[layout.target(0, i)][0][0] & bit}
        assert active == set(live)
        check(layout, records, times, live, end)
    return a, b


if __name__ == "__main__":
    rng = Random(139)
    total = masks = links = 0
    for k in range(1, 8):
        n = 1
        L = 2*k+1
        C = L*(L+1)*(L+2)//3
        while 5*n <= C or 3*k*(k+1)//2+2 > n:
            n *= 2
        for size, pad in [(n, 0), (n, 11)] + ([(4096, 0)] if k == 1 else []):
            layout = Layout(k, size, pad)
            order = list(range(size))
            rng.shuffle(order)
            compare(layout, *complete(layout, order), True)
            total += 2
            masks += 1 << (L-1)
            links += L+k+1
            print("k", k, "n", size, "m", layout.m, "names", 2*C-3*L-2+9*size)
    print("descriptions", total, "compressed clock assignments", masks, "edges", links)
