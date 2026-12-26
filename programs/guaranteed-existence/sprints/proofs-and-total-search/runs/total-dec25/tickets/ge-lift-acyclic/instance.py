"""Visit every vertex on one physical input. No need to store the whole graph."""

from itertools import combinations
from random import Random

from finite import members, parent, pyramid


def inputs(wire, p, m, extra):
    r = 16 * (p - 1).bit_length()
    n = 64 * r * p
    rng = Random(839)
    lines = [sum(1 << i for i in rng.sample(range(n), r)) for _ in range(m + extra)]
    for size in range(1, p + 1):
        for support in combinations(range(len(lines)), size):
            mask = 0
            for i in support:
                mask ^= lines[i]
            divisor = 2 if support[-1] < m else 4
            assert divisor * mask.bit_count() >= size * r
    seed = wire.binary_input(rng.getrandbits(n), n, rng)
    bits = [(seed & mask).bit_count() & 1 for mask in lines]
    return bits[:m], bits[m:]


def matching(wire, p, graph, bits):
    sides, edges, groups = graph
    verified = wire.verify(p, graph, bits)
    ports = {}
    tags = []
    arcs = []
    valid = []
    for v, inc, ids in groups:
        site = len(tags)
        for e in [-1, *inc]:
            ports[v, e] = len(tags)
            tags.append(None)
        use = [ports[v, e] for e in inc if bits[e]]
        start, end = [ports[v, -1]], use
        if not sides[v]:
            start, end = end, start
        first = None
        for j, pat in enumerate(wire.patterns(inc, ids)):
            fail = all(bits[i] == b for i, b in pat.items())
            assert fail == ((v, j) in verified)
            if fail and first is None:
                first = len(tags)
            tags.extend([len(valid)] * 2)
            valid.append(fail)
        missing = abs(len(start) - len(end))
        if missing:
            assert first is not None and missing <= 2
            min(start, end, key=len).extend(range(first, first + missing))
        free = sorted(set(range(site, len(tags))) - set(start + end))
        path = [start[0], *free, end[0]]
        arcs.extend(zip(path, path[1:]))
        arcs.extend(zip(start[1:], end[1:], strict=True))

    w = len(tags)
    roots = list(range(w, w + p))
    tags += [None] * p
    for i, (v, u) in enumerate(edges):
        if bits[i]:
            arcs.append((ports[v, i], ports[u, i]))
    left = [ports[v, -1] for v, side in enumerate(sides) if not side]
    right = [ports[v, -1] for v, side in enumerate(sides) if side]
    arcs.extend(zip(left + roots, right, strict=True))
    succ = dict(arcs)
    prev = {y: x for x, y in arcs}
    assert len(arcs) == len(succ) == len(prev)
    assert all(i < w for i in prev)
    assert all(x in succ or valid[tags[x]] for x in range(w + p))
    assert w == 2 * len(edges) + len(sides) + 2 * len(valid)
    return w, succ, prev, tags, valid


def descent(p, preds, bits, valid):
    k = len(bits)
    first = len(valid)
    ports = [[] for _ in range(2 * k)]
    levels = []
    length = []
    succ = []
    for i, need in enumerate(preds):
        sub = list(members(need))
        length.append(1 + max((length[t] for t in sub), default=0))
        for t in sub:
            ports[t].append(i)
        ports[k + i].append(i)
        levels.append(p + k + 1 if bits[i] else length[i])
        succ.append(k + i if bits[i] else next((t for t in sub if not bits[t]), None))
        valid.append(not bits[i] and all(bits[t] for t in sub))
    for i in range(k):
        if i:
            ports[k + i].append(k + i - 1)
        levels.append(p + k - i)
        succ.append(k + i + 1 if i + 1 < k else (None if bits[-1] else k - 1))
    ports[k - 1].append(2 * k - 1)
    assert max(map(len, ports)) == 2
    valid.append(bool(bits[-1]))
    labels = list(range(first, first + k)) + [first + k] * k
    return succ, ports, levels, labels


def audit(p, w, succ, prev, tags, valid, blocks):
    routes, ports, levels, labels = blocks
    f = len(valid)
    top = (w + f + p) // p
    root = (0, top, 2 * w)

    def out(v, j, i):
        if j > top:
            if j == top + 1 and valid[i - 2 * w - 1]:
                return None
            return v, j - 1, i
        if j:
            u = succ.get(i) if i < w + p else i - p
            return None if u is None else (v, j - 1, u)
        target = routes[v]
        if target is not None:
            return target, top, ports[target].index(v) * w + i
        return None

    def prior(v, j, i):
        if j > top:
            return None if j == top + 2 else (v, j + 1, i)
        if j < top:
            u = prev.get(i) if i < w else i + p
            return None if u is None else (v, j + 1, u)
        q, t = divmod(i, w)
        if q < len(ports[v]):
            name = ports[v][q]
            if routes[name] == v:
                return name, 0, t
        if v == 0 and 2 * w < i <= 2 * w + f and not valid[i - 2 * w - 1]:
            return v, j + 1, i
        return None

    def level(v, j, i):
        assert 0 <= v < len(routes)
        if 0 <= j <= top:
            assert 0 <= i < w + j * p
        else:
            assert v == 0 and j in (top + 1, top + 2) and 2 * w < i <= 2 * w + f
        return levels[v] * (top + 3) + j

    def nodes():
        for v in range(len(routes)):
            for j in range(top + 1):
                for i in range(w + j * p):
                    yield v, j, i
        for t in range(f):
            for j in [top + 1, top + 2]:
                yield 0, j, 2 * w + 1 + t

    assert prior(*root) is None and out(*root) is not None
    seen = set()
    isolated = sinks = size = 0
    for x in nodes():
        v, j, i = x
        size += 1
        y = out(*x)
        z = prior(*x)
        if y is not None:
            assert prior(*y) == x and level(*y) < level(*x)
        else:
            tag = i - 2 * w - 1 if j > top else (labels[v] if j == 0 else tags[i])
            assert valid[tag]
            seen.add(tag)
            sinks += 1
            isolated += z is None
        if z is not None:
            assert out(*z) == x and level(*z) > level(*x)
    assert size == len(routes) * ((top + 1) * w + p * top * (top + 1) // 2) + 2 * f
    assert seen == {i for i in range(f) if valid[i]}
    return size, sinks, isolated, len(seen)


if __name__ == "__main__":
    prime = 3
    wire = parent("wiring")
    graph = wire.graph(prime)
    preds = pyramid(prime)
    old, extra = inputs(wire, prime, 3 * len(graph[1]), len(preds))
    partial = matching(wire, prime, graph, old)
    blocks = descent(prime, preds, extra, partial[-1])
    print("Vertices, sinks, isolates, answers", audit(prime, *partial, blocks))
