"""Replay exact implementations, reports and all small interval patterns."""

from itertools import product
from random import Random

from scan import Scan


def read(p, x, i, table):
    s = p.initial
    addr = cells = 0
    starts = []
    last = False
    for t in range(p.N):
        kind, j, lo, hi = p.gate(t, s)
        if kind == "V":
            assert j == cells < p.h
            if not last:
                starts.append(t)
            cells += 1
            v = (table >> j) & 1
        else:
            assert (kind, j) == ("ix"[addr % 2], addr//2)
            v = ((x if kind == "x" else i) >> (p.n-1-j)) & 1
            addr += 1
        s = (lo, hi)[v]
        last = kind == "V"
        if t+1 == 2*p.m+p.h:
            selected = (i//p.B)*p.B
            bits = sum(((table >> (selected+k)) & 1) << (p.B-1-k) for k in range(p.B))
            assert s == ("keep", bits, int((x >> p.ell) == (i >> p.ell)))
    assert (addr, cells) == (2*p.n, p.h)
    if p.fixed:
        assert starts == [0, 1+2*p.m]
    else:
        pfx = (i//(p.S*p.B)) * (p.S*p.B)
        assert starts == ([2*p.a] if pfx else []) + [2*p.m+pfx]
    assert p.answer(s) == (int(x == i) & (table >> i))


def explore(p, save=False):
    # All reachable labels by layer. Track exact read prefixes as external
    # checks, retaining the largest run count for each previous gate kind.
    live = {(p.initial, False): (0, 0, 0)}
    starts = set()
    graph = []
    peak, edges = 1, 0
    for t in range(p.N):
        nxt, layer = {}, {}
        for (s, last), (addr, cells, runs) in live.items():
            assert addr + cells == t
            gate = p.gate(t, s)
            assert layer.setdefault(s, gate) == gate
            kind, j, lo, hi = gate
            table = kind == "V"
            if table:
                assert j == cells < p.h
                cells += 1
                if not last:
                    runs += 1
                    starts.add(t)
            else:
                assert addr < 2*p.n
                assert (kind, j) == ("ix"[addr % 2], addr//2)
                addr += 1
            assert runs <= 2
            for child in (lo, hi):
                key = child, table
                a, c, r = nxt.get(key, (addr, cells, 0))
                assert (a, c) == (addr, cells)
                nxt[key] = addr, cells, max(runs, r)
                edges += 1
        if save:
            graph.append(layer)
        peak = max(peak, len(layer))
        assert peak <= p.cap
        live = nxt
    for (s, _), (a, c, _) in live.items():
        assert a == 2*p.n and c == p.h and p.answer(s) in (0, 1)
    assert len({s for s, _ in live}) <= p.cap
    if p.fixed:
        assert starts == {0, 1+2*p.m}
    else:
        assert starts == {2*p.a} | {2*p.m+j*p.S*p.B for j in range(p.R)}
    print("reach", p.n, "fixed" if p.fixed else "path", peak, len(starts), edges)
    return graph, edges


def encode(graph, n, table):
    # Omit unreachable labels, padded bits and terminal identity maps.
    # There is one second window for each first cut label.
    N = len(graph)

    def window(t):
        c = min(N, t+2*n+1)
        row = [{s: (table >> j) & 1 if kind == "V" else 0
                for s, (kind, j, _, _) in graph[u].items()} for u in range(t, c)]
        jump = {}
        if c < N:
            for root in graph[c]:
                u, s = c, root
                while u < N:
                    kind, j, lo, hi = graph[u][s]
                    if kind != "V":
                        break
                    s = (lo, hi)[(table >> j) & 1]
                    u += 1
                jump[root] = u, s
        return row, jump

    first = window(0)
    return first, {s: window(u) for s, (u, _) in first[1].items()}


def decode(graph, initial, n, i, report):
    # The decoder never gets the table. Return the actual terminal label.
    def move(t, s, reply):
        kind, j, lo, hi = graph[t][s]
        if kind != "V":
            reply = (i >> (n-1-j)) & 1
        assert reply is not None
        return (lo, hi)[reply]

    t, s = 0, initial
    first, rest = report
    pair = first
    for r in range(2):
        row, jump = pair
        for bits in row:
            s = move(t, s, bits[s])
            t += 1
        if t == len(graph):
            return s, 0
        cut_label = s
        t, s = jump[s]
        if r == 0:
            pair = rest[cut_label]
    suffix = len(graph)-t
    while t < len(graph):
        s = move(t, s, None)
        t += 1
    return s, suffix


def mixed(n):
    # Full read-once test of the report. The first address wire chooses
    # short or long first runs. The first table reply changes the length
    # of that run again. A later address chooses the middle block length.
    # Compare terminal labels including a parity bit, with no accuracy premise.
    h, D = 1 << n, 2*n
    start = (0, 0, 0, 0, 0)
    graph, live = [], {start}
    for t in range(h+D):
        layer, new = {}, set()
        for s in live:
            a, v, block, gap, parity = s
            assert a+v == t
            addr = a == 0 or v == h or (v == block and (a == 1 or a < gap))
            kind = "ix"[a % 2] if addr else "V"
            j = a//2 if addr else v
            assert (j < n) if addr else (j < h)

            def step(b):
                if a == 0:
                    return 1, 0, 1 if b else D+1, 0, b
                if v == 0:
                    return a, 1, block+b, 0, parity ^ b
                if addr:
                    return a+1, v, block, (2+b if a == 1 else gap), parity ^ b
                return a, v+1, block, gap, parity ^ b

            layer[s] = kind, j, step(0), step(1)
            new.update(layer[s][2:])
        graph.append(layer)
        live = new
    return graph, start


def role_words():
    # Unique decompositions A^l T^p A^m T^(h-p) A^r with m>0,
    # plus one table run. All possible counts of the trailing A's.
    total = tail = 0
    for n in range(1, 13):
        h, d = 1 << n, 2*n
        N = h+d
        for left in range(d+1):
            for gap in range(d-left+1):
                for p in (range(1, h) if gap else (0,)):
                    end = left+p
                    begin = end+gap
                    stop = left+gap+h

                    def exit_at(t):
                        c = min(t+d+1, N)
                        if left <= c < end:
                            return end
                        if begin <= c < stop:
                            return stop
                        return c

                    t = exit_at(exit_at(0))
                    assert stop <= t <= N
                    tail += t < N
                    total += 1
    print("all role words, nonempty suffix", total, tail)


def main():
    rng = Random(3715)
    edges = inputs = reports = long = 0
    for fixed in (False, True):
        for n in range(2, 10 if fixed else 14):
            p = Scan(n, fixed)
            graph, count = explore(p, n <= 3)
            edges += count
            if n <= 3:
                for x, i, v in product(range(p.h), range(p.h), range(1 << p.h)):
                    read(p, x, i, v)
                    inputs += 1
                for v in range(1 << p.h):
                    report = encode(graph, n, v)
                    for i in range(p.h):
                        state, _ = decode(graph, p.initial, n, i, report)
                        assert p.answer(state) == (v >> i) & 1
                        reports += 1
        for n in range(4, 17):
            p = Scan(n, fixed)
            for i in [0, 1, p.h-1, p.h-p.B, p.h//2, rng.randrange(p.h)]:
                for x in (i, i ^ 1, i ^ (p.h//2)):
                    read(p, x, i, rng.getrandbits(p.h))
                    long += 1
    print("reply edges, small inputs, diagonal answers, further runs", edges, inputs, reports, long)
    role_words()
    decoded = suffix = 0
    for n in (4, 5, 6):
        graph, start = mixed(n)
        for v in [0, (1 << (1 << n))-1] + [rng.getrandbits(1 << n) for _ in range(100)]:
            report = encode(graph, n, v)
            for i in range(1 << n):
                s, length = decode(graph, start, n, i, report)
                y = start
                for layer in graph:
                    kind, j, lo, hi = layer[y]
                    bit = ((v >> j) if kind == "V" else (i >> (n-1-j))) & 1
                    y = (lo, hi)[bit]
                assert s == y and s[0:2] == (2*n, 1 << n)
                decoded += 1
                suffix += length > 0
    assert 0 < suffix < decoded
    print("variable-boundary checks, positive suffix", decoded, suffix)


if __name__ == "__main__":
    main()
