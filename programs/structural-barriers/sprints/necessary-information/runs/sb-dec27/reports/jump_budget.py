"""Compile the intermediate-layer lookup graphs and check actual gate paths."""

from collections import Counter, defaultdict
from itertools import product
from math import ceil, log2
from random import Random


def build(n, extra):
    h = 1 << n
    length = h + 2*n
    cap = ceil(n / log2(n))
    ell = min(n, max(0, extra.bit_length()-1))
    block = 1 << ell
    slack = block if ell else 0
    top = n - ell
    parts = min(top, cap-1)
    cuts = [top*j//parts for j in range(parts+1)] if parts else [0]
    peak = max((1 << (y-x) for x, y in zip(cuts, cuts[1:])), default=1)

    def enter(t, j, flag):
        if j < parts:
            return ("digit", j, 0, 0, flag)
        assert (t-2*top) % block == 0
        return ("local", t, 0, flag)

    def wait(t, j, digit, flag):
        end = cuts[j+1]
        size = 1 << (n-end)
        radix = 1 << (end-cuts[j])
        if (t-2*end) % (size*radix) == digit*size:
            return enter(t, j+1, flag)
        return ("wait", j, digit, flag)

    def step(t, state):
        tag, *args = state
        if tag == "digit":
            j, u, d, f = args
            bit = cuts[j] + u//2
            if u % 2 == 0:
                return bit, tuple((tag, j, u+1, 2*d+b, f) for b in (0,1))
            def advance(b):
                match = f & (d % 2 == b)
                if bit+1 == cuts[j+1]:
                    return wait(t+1, j, d, match)
                return (tag, j, u+1, d, match)
            return n+bit, (advance(0), advance(1))
        if tag == "wait":
            j, d, f = args
            return 2*n+t-2*cuts[j+1], (wait(t+1, j, d, f),)*2
        if tag == "suffix":
            return t, (state,)*2
        start, d, f = args
        r = t-start
        if r < 2*ell:
            bit = top+r//2
            if r % 2 == 0:
                return bit, tuple((tag, start, 2*d+b, f) for b in (0,1))
            return n+bit, tuple((tag, start, d, f & (b == d%2)) for b in (0,1))
        z = r-2*ell
        base = start-2*top
        def nxt(j, g):
            return ("suffix", g) if z+1 == block else (tag, start, j, g)
        if z == 0:
            return 2*n+base+d, (nxt(d,0), nxt(d,f))
        a = 1 << (z.bit_length()-1)
        return 2*n+base+(d ^ 1)*a+z-a, (nxt(d//2 if z+1 == 2*a else d,f),)*2

    # Only the compiled layer and gate index will be visible to the reader.
    root = enter(0, 0, 1)
    rank = {root}
    coords, wires, layers = {}, {}, Counter()
    cursor = {}
    width = 2*ell+8
    for t in range(length+1):
        later = set()
        local = defaultdict(list)
        for state in sorted(rank):
            if state[0] == "local":
                local[state[1]].append(state)
            else:
                layer = t + (slack if state[0] == "suffix" else 0)
                coords[t,state] = (layer, layers[layer])
                layers[layer] += 1
            if t == length:
                assert state[0] == "suffix"
                wires[t,state] = state[1]
            else:
                wire, dest = step(t,state)
                later.update(dest)
                wires[t,state] = wire, tuple((t+1,v) for v in dest)
        for start, states in local.items():
            y = cursor.get(start,start)
            for j,state in enumerate(states):
                layer = y+j//width
                coords[t,state] = (layer,layers[layer])
                layers[layer] += 1
            cursor[start] = y+(len(states)+width-1)//width
            assert cursor[start] <= start+2*ell+block+slack
        rank = later
    graph = {}
    for v,op in wires.items():
        key = coords[v]
        assert key not in graph
        if isinstance(op, int):
            graph[key] = op
        else:
            wire, dest = op
            graph[key] = wire, tuple(coords[u] for u in dest)
    assert max(layers) <= length+extra
    assert max(layers.values()) <= 8*parts*peak + 3*width+2
    # Propagate used sets and maximal run counts on all incoming histories.
    used = {coords[0,root]: 0}
    ends = {coords[0,root]: {False:0}}
    for v in sorted(graph):
        history = used[v]
        op = graph[v]
        if isinstance(op,int):
            assert history == (1 << length)-1
            assert v[0] == length+slack
            continue
        w, dest = op
        assert 0 <= w < length and not history & (1 << w)
        table = w >= 2*n
        count = max(k+int(table and not last) for last,k in ends[v].items())
        assert count <= cap
        for u in dest:
            assert v[0] < u[0]
            mask = history | (1 << w)
            assert used.setdefault(u, mask) == mask
            seen = ends.setdefault(u,{})
            seen[table] = max(count, seen.get(table,0))
    return graph, coords[0,root], max(layers.values())


def run(graph, start, n, i, x, table):
    gate = start
    while isinstance(graph[gate],tuple):
        wire, dest = graph[gate]
        if wire < n:
            value = i >> (n-1-wire)
        elif wire < 2*n:
            value = x >> (2*n-1-wire)
        else:
            value = table >> (wire-2*n)
        gate = dest[value & 1]
    assert graph[gate] == ((i == x) & (table >> i))


def main():
    rng = Random(150991)
    full = samples = cases = 0
    for n in range(2,11):
        h = 1 << n
        length = h+2*n
        budgets = range(length+1) if n <= 6 else sorted(
            {0, length} | {2**k-j for k in range(n+1) for j in (0,1)})
        widths = {}
        for extra in budgets:
            graph, start, widths[extra] = build(n,extra)
            cases += 1
            if n <= 3:
                for i,x,v in product(range(h),range(h),range(1 << h)):
                    run(graph,start,n,i,x,v)
                    full += 1
            else:
                for j in range(40):
                    i = rng.randrange(h)
                    x = rng.randrange(h) if j%2 else i
                    run(graph,start,n,i,x,rng.getrandbits(h))
                    samples += 1
        print(n, len(widths), [(x,widths[x]) for x in (0,1 << (n//2),h)])
    print(f"{cases} graphs, {full} exhaustive and {samples} sampled paths")


if __name__ == "__main__":
    main()
