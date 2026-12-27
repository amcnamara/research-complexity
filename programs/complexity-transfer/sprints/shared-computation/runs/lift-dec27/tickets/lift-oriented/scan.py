"""Replay opposite-polarity covers, the disjoint scan, and sink lower bounds."""
from itertools import combinations, product


def children(n):
    return {i: (i+t+1, i+t+2) for t in range(n-1)
            for i in range(t*(t+1)//2, (t+1)*(t+2)//2)}


def bad(n, z, neg):
    count = n*(n+1)//2
    w = z ^ ((1 << count)-1 if neg else 0)
    yield from ([-1] if not w & 1 else [])
    links = children(n)
    for v in range(count):
        if w >> v & 1 and not any(w >> u & 1 for u in links.get(v, ())):
            yield v


def scan(n):
    count = n*(n+1)//2
    groups = {}
    for x, y in product(range(1 << count), repeat=2):
        missing = ((1 << count)-1) ^ (x & y)
        v = missing.bit_length()-1
        assert v in bad(n, x & y, True)
        branch = (v, v >= 0 and bool(x >> v & 1))
        rows, cols, volume = groups.setdefault(branch, [set(), set(), 0])
        rows.add(x)
        cols.add(y)
        groups[branch][2] = volume+1
    assert len(groups) == 2*count+1
    assert all(len(x)*len(y) == v for x, y, v in groups.values())
    return len(groups)


def forces(n, neg):
    count = n*(n+1)//2
    links = children(n)
    total = 0
    for label in range(-1, count):
        # Descend from the requested site to the apex in reverse.
        path = set()
        v = label
        while v >= 0:
            path.add(v)
            v = next((i for i in links if v in links[i]), -1)
        base = sum(1 << j for j in path)
        if neg:
            base ^= (1 << count)-1
            vary = [] if label == -1 else [label]
        else:
            vary = [0] if label == -1 else links.get(label, ())
        witnesses = []
        for choices in product((0, 1), repeat=len(vary)):
            z = [base, base]
            for v, side in zip(vary, choices):
                assert not (base >> v & 1)
                z[side] |= 1 << v
            a, b = z
            assert list(bad(n, a & b, neg)) == [label]
            witnesses.append(z)
        for (a, b), (c, d) in combinations(witnesses, 2):
            assert label not in bad(n, a & d, neg) or label not in bad(n, c & b, neg)
        total += len(witnesses)
    return total


def cover(n):
    # A new active entry discards all requirements except the indicated one.
    # A local name is (site, partial transcript). Entries have empty transcript.
    count = n*(n+1)//2
    links = children(n)
    nodes = set()
    edges = set()
    sinks = {}
    for v in range(-1, count):
        reads = [0] if v == -1 else links.get(v, ())
        for a, b in product(range(1 << len(reads)), repeat=2):
            trail = ()
            current = v, trail
            nodes.add(current)
            for j, u in enumerate(reads):
                for value in (a >> j & 1, b >> j & 1):
                    trail += (value,)
                    dest = (u, ()) if value and len(trail) > 1 and trail[-2] else (v, trail)
                    edges.add((current, dest))
                    nodes.add(dest)
                    current = dest
                    if not value:
                        break
                if current[0] != v:
                    assert a & b & (1 << j)
                    break
            else:
                assert not a & b
                sinks[current] = v
    assert all(sum(p == key for p, _ in edges) == 2 for key in nodes-sinks.keys())
    assert not any(p in sinks for p, _ in edges)
    assert {q for _, q in edges} | {(-1, ())} == nodes
    return len(nodes), len(sinks)


if __name__ == "__main__":
    for n in range(1, 8):
        j = n*(n-1)//2
        negative = forces(n, True)
        positive = forces(n, False)
        assert negative == n*(n+1)+1 and positive == 2+4*j+n
        if n <= 3:
            assert scan(n) == negative
        graph = cover(n)
        assert graph == (4+10*j+n, positive)
        print("side", n, "complemented terms", negative, "product nodes, sinks", graph)
