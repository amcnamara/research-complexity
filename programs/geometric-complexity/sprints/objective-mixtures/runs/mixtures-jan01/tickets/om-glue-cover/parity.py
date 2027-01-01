"""Finite checks of tripartite simplex faces with matching additions."""
from itertools import combinations, product


def edge(i, x, j, y):
    return (i, x, j, y)


def edge_list(x):
    return [edge(i, x[i], j, x[j]) for i, j in combinations(range(3), 2)]


def independent(points, m):
    # An odd maximal minor suffices for real independence.
    idx = {edge(i, x, j, y): k for k, (i, j, x, y) in enumerate(
        (i, j, x, y) for i, j in combinations(range(3), 2)
        for x, y in product(range(m), repeat=2))}
    basis = {}
    for x in points:
        v = sum(1 << idx[f] for f in edge_list(x))
        while v:
            k = v.bit_length()
            if k not in basis:
                basis[k] = v
                break
            v ^= basis[k]
        assert v


def reading(x, r, cross):
    j = sum(a != 0 for a in x)
    if not j:
        return 3
    if j == 1:
        return int(max(x) <= r)
    if j == 2:
        d = next(f for f in edge_list(x) if f[1] and f[3])
        return int(max(x) <= r and d[1] != d[3] and d not in cross)
    neighbors = [tuple(a if b else 0 for a, b in zip(x, bits))
                 for bits in product((0, 1), repeat=3) if sum(bits) in (1, 2)]
    return 3 + sum((1 if z.count(0) == 1 else -1)*reading(z, r, cross) for z in neighbors)


def verify(r):
    m = r+2
    selected = range(1, r+1)
    extra = [edge(i, x, j, y) for i, j in combinations(range(3), 2)
             for x, y in product(selected, repeat=2) if x != y]
    forbidden = [sum(1 << extra.index(f) for f in edge_list(x) if f[1] != f[3])
                 for x in product(selected, repeat=3) if len(set(x)) > 1]
    count = detailed = 0
    for mask in range(1 << len(extra)):
        if any(mask & bad == bad for bad in forbidden):
            continue
        count += 1
        if r > 2 and count % 211:
            continue
        cross = {f for j, f in enumerate(extra) if mask & (1 << j)}
        expected = {(a, a, a) for a in selected}
        zeros = set()
        for x in product(range(m), repeat=3):
            v = reading(x, r, cross)
            assert v >= 0
            if not v:
                zeros.add(x)
            if x.count(0) == 2 and max(x) > r:
                expected.add(x)
            if x.count(0) == 1:
                d = next(f for f in edge_list(x) if f[1] and f[3])
                if max(x) > r or d[1] == d[3] or d in cross:
                    expected.add(x)
        assert zeros == expected
        independent(zeros, m)
        detailed += 1
    return count, detailed


def trade(m):
    triples = list(product(range(m), repeat=3))
    bodies = [{e: (i*i + i*k + 31*k) % 113 for i, e in enumerate(sorted(
        {f for v in triples for f in edge_list(v)}))} for k in range(8)]
    scores = {e: [sum(z[f] for f in edge_list(e)) for z in bodies] for e in triples}
    heights = {e: max(scores[e]) for e in triples}
    delta = {}
    checks = 0
    for e in triples:
        for y in triples:
            if any(a == b for a, b in zip(e, y)):
                continue
            cube = [(sum(bits) % 2, tuple(pair[b] for pair, b in zip(zip(e, y), bits)))
                    for bits in product((0, 1), repeat=3)]
            d = sum((-1)**bit * heights[v] for bit, v in cube)
            delta[e, y] = d
            if (y, e) in delta:
                assert d == -delta[y, e]
            for i in range(len(bodies)):
                assert sum((-1)**bit * scores[v][i] for bit, v in cube) == 0
                if d >= 0 and all(scores[v][i] == heights[v] for bit, v in cube if bit == 0):
                    assert all(scores[v][i] == heights[v] for _, v in cube)
                    checks += 1
    return len(delta), checks


if __name__ == "__main__":
    print("two", verify(2))
    print("three", verify(3))
    print("oriented trades", trade(5))
