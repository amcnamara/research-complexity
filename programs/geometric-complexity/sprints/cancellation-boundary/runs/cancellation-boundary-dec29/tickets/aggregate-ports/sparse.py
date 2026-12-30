"""Fixed routed examples for the sparse face transfer on the same host."""
from collections import Counter
from itertools import combinations, product
from paired import data, out, pair


def check_graph(r, graph, cross):
    # Independent masks for a fixed small test graph. No score oracle.
    deg = Counter(i for e in graph for i in e)
    lengths = [max(1, deg[i]-1) for i in range(r)]
    m = 4*((sum(lengths)+2*r+3)//4)
    names = iter(range(2*r, m))
    chains = [[next(names) for _ in range(t)] for t in lengths]
    live = {b for g in chains for b in g}
    ext = [((6*i+2, 2*i), (6*i+5, (2*i+1+cross) % m)) for i in range(r)]
    connectors, gates, idle, endpoints = [], [], [], {}
    bound, first, slack = set(), set(), set()
    for i, chain in enumerate(chains):
        for a, b in zip(chain, chain[1:]):
            connectors.append((3*a+2, 3*b+1))
            bound.update(connectors[-1])
        free = [3*a for a in chain]+[3*chain[0]+1, 3*chain[-1]+2]
        gates.append(free.pop())
        bound.add(gates[-1])
        for e in graph:
            if i in e:
                v = free.pop()
                endpoints[e, i] = v
                if i == e[0]:
                    first.add(v)
                else:
                    slack.add(v)
        idle.extend(free)
        slack.update(free)
    bound |= first
    assert bound.isdisjoint(slack)
    assert bound | slack == {3*i+j for i in live for j in range(3)}
    assert all(any(3*b+j in bound for j in range(3)) for b in live)
    centers = {e: 3*m+j for j, e in enumerate(graph)}
    assert max(centers.values(), default=0) < 9*m//2
    inputs = [x for x in product((0, 1), repeat=r)
              if all(x[i]+x[j] <= 1 for i, j in graph)]
    count = 0
    for mask in product((0, 1), repeat=r):
        columns = {}
        for x in inputs:
            bits = [0]*m
            for i, g in enumerate(chains):
                for b in g:
                    bits[b] = x[i]
            taken, exits = set(), {}
            for a, b in connectors:
                if bits[a//3]:
                    exits.update({a: a//3, b: b//3})
                else:
                    taken.add(pair(a, b))
            for (i, j), c in centers.items():
                p, q = endpoints[(i, j), i], endpoints[(i, j), j]
                leave, join = (p, q) if x[i] else (q, p)
                exits[leave] = leave//3
                taken.add(pair(join, c))
            for p in idle:
                exits[p] = p//3
            for i, ((a, alpha), (b, beta)) in enumerate(ext):
                p = gates[i]
                if x[i]:
                    exits[p] = p//3
                    if mask[i]:
                        taken.add(pair(a, b))
                    else:
                        exits[a] = alpha
                        exits[b] = beta
                else:
                    taken.add(pair(a, p))
                    exits[b] = beta
            matched = {q for e in taken for q in e[1:]}
            for v in range(9*m//2):
                if v not in matched and v not in exits:
                    exits[v] = 0
            p, _, _ = data(m, bits, taken, exits, 2)
            loss = sum(bits[v//3]+(exits.get(v) == v//3) for v in bound)
            loss += sum(2*bits[v//3] for v in slack)
            loss -= 2*(sum(p['z', v] for v in range(3*m))+p['aggregate'])
            assert loss == 0
            assert p["aggregate"] == sum(t*v for t, v in zip(lengths, x))
            columns[x] = p
            count += 1
        zero = columns[(0,)*r]
        change = []
        for i in range(r):
            col = Counter(columns[tuple(int(j == i) for j in range(r))])
            col.subtract(zero)
            change.append(col)
        if not any(mask):
            base = change
        for i, ((a, alpha), (b, beta)) in enumerate(ext):
            row = Counter(base[i])
            if mask[i]:
                row.update({pair(a, b): 1, out(a, alpha): -1, out(b, beta): -1})
            assert row == change[i]
        for x, reading in columns.items():
            row = Counter(zero)
            for j, v in enumerate(x):
                if v:
                    row.update(change[j])
            assert row == reading
    return m, count


def local():
    for x, y in product((0, 1), repeat=2):
        exits = [f for f in (0, 1) if x+f-2*x*f+2*y*f == 0]
        assert exits == ([x] if x+y <= 1 else [])
        # The no-bit chart uses two complemented private rows.
        # Both bridges have already been matched to the ports or their
        # corresponding private rows, leaving availabilities 1-x and 1-y.
        rows = [(l, r, f) for l, r, f in product((0, 1), repeat=3)
                if l == 1-x and l+r == 1 and r+f == 1-y]
        assert rows == ([(1-x, x, 1-x-y)] if x+y <= 1 else [])
    # Pair t, first fallback a and second fallback b.
    for x, w in product((0, 1), repeat=2):
        rows = [(t, a, b) for t, a, b in product((0, 1), repeat=3)
                if t+a == x and t+b == 1 and t <= w and a <= 1-w]
        assert rows == [(w*x, x-w*x, 1-w*x)]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    local()
    tests = [(4, list(combinations(range(4), 2))),
             (5, [(0, 1), (0, 2), (2, 3)]),
             (6, [(0, i) for i in range(1, 6)]),
             (6, [(i, j) for i in range(3) for j in range(3, 6)])]
    for r, graph in tests:
        for cross in (0, 3):
            print(r, len(graph), "fallback shift", cross, "labels and checks",
                  check_graph(r, graph, cross))
