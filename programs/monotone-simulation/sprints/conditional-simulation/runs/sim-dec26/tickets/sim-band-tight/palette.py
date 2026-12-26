"""Test rank representatives on mixed weights and in a small native graph."""
from itertools import combinations, product
from math import comb


def pattern_sets(u, sigma):
    p = len(sigma)
    b = (u+1)//2
    assert u >= max(6, 4*p+4)
    signal = [frozenset((4*i, 4*i+1)) for i in range(p)]
    core = set(range(4*p, 4*p+b-2*p))
    parts = []
    for i, bit in enumerate(sigma):
        x, y, z, w = range(4*i, 4*i+4)
        core.update((x, y) if bit else (z, w))
        parts.extend([{x, z}, {y, w}] if bit else [{x, y}, {z, w}])
    assert len(core) == b
    extra = iter(range(4*p, u))
    parts.extend([{next(extra), next(extra)} for _ in range(b-1-2*p)])
    for part, vertex in zip(parts, extra):
        part.add(vertex)
    assert len(parts) == b-1 and max(map(len, parts))-min(map(len, parts)) <= 1
    assert set.union(*parts) == set(range(u))
    assert sum(map(len, parts)) == u
    return signal, core, parts


def pairs(vertices):
    return {frozenset(a) for a in combinations(vertices, 2)}


def witnesses(u, sigma):
    signal, core, parts = pattern_sets(u, sigma)
    edges = pairs(range(u))
    yes = pairs(core)
    no = edges - set.union(*(pairs(a) for a in parts))
    zeros = {e for e, b in zip(signal, sigma) if not b}
    ones = set(signal) - zeros
    assert ones <= yes & no and not zeros & (yes | no)
    b = (u+1)//2
    q, rem = divmod(u, b-1)
    top = comb(u, 2)-(b-1-rem)*comb(q, 2)-rem*comb(q+1, 2)
    assert len(no) == top and len(yes) == comb(b, 2)
    # Walk both certificates through every mixed layer.
    y = set(yes)
    n = set(no)
    add = edges - y - zeros
    remove = n - ones
    count = 1
    for _ in range(len(no)-len(yes)):
        y.add(add.pop())
        n.remove(remove.pop())
        assert yes <= y and n <= no
        assert not zeros & y and ones <= n
        count += 1
    assert len(y) == len(no) and len(n) == len(yes)
    return count, yes, no


def tiny(bit):
    # For six vertices a single switch fills two parts of size three.
    clique = {0, 1, 4} if bit else {2, 3, 4}
    partition = [{0, 2, 4}, {1, 3, 5}] if bit else [{0, 1, 4}, {2, 3, 5}]
    return pairs(clique), pairs(range(6)) - set.union(*(pairs(p) for p in partition))


def nested():
    # Six data vertices in a sixteen-vertex graph. The common clique
    # has five vertices. Five outsiders have six allowed edges each.
    e6 = pairs(range(6))
    common = pairs(range(11)) - e6
    extra = [frozenset((a, b)) for a in range(11, 16) for b in range(6)]
    e16 = pairs(range(16))
    assert len(common) == 40
    signal = frozenset((0, 1))
    direct = [witnesses(16, [bit])[1:] for bit in (0, 1)]
    inner = [(common | y, common | n | set(extra)) for y, n in map(tiny, (0, 1))]
    yes, no = zip(*(direct + inner))
    assert all(not y <= n for y, n in product(yes, no))

    def row(g, t, d):
        a, b = any(y <= g for y in yes), all(not g <= n for n in no)
        assert a <= b
        c = int(signal in g)
        if a:
            return (1 if t else c, 1)
        if not b:
            return (c if t == d-1 else 0, 0)
        raise AssertionError("missing representative")

    count = checks = partial = 0
    for d in range(1, 8):
        for length in range(1, d+1):
            for start in range(3, 11-length):
                for shift in range(d-length+1):
                    fill = 49+shift-start-len(common)
                    assert 0 <= fill <= len(extra)
                    for order in (extra, extra[::-1], extra[::2]+extra[1::2]):
                        keys = set()
                        for bit in (0, 1):
                            for edges, reps, base, offset in (
                                    (e6, tiny(bit), common | set(order[:fill]), start),
                                    (e16, direct[bit], set(), 49+shift)):
                                y, n = reps
                                low = y | set(list(edges-y-{signal})[:offset-len(y)])
                                take = offset+length-1-bit
                                high = set(list(n-{signal})[:take])
                                if bit:
                                    high.add(signal)
                                assert len(low | base) == 49+shift
                                assert len(high | base) == 49+shift+length-1
                                first = row(low | base, shift, d)
                                last = row(high | base, shift+length-1, d)
                                assert first == (1 if shift else bit, 1)
                                assert last == (bit if shift+length == d else 0, 0)
                                keys.update((first, last))
                                checks += 2
                        assert (0, 0) in keys and (1, 1) in keys
                        if d == length:
                            assert len(keys) == 4
                            count += 1
                        else:
                            partial += 1
    return checks, count, partial


def exhaust():
    # Smaller than the asymptotic bound. Use the two parts directly.
    v = 6
    edges = {e: 1 << i for i, e in enumerate(pairs(range(v)))}
    masks = [sum(edges[e] for e in pairs(c)) for c in combinations(range(v), 3)]
    def mask(edgeset):
        return sum(edges[e] for e in edgeset)

    reps = [(mask(y), mask(n)) for y, n in map(tiny, (0, 1))]
    signal = edges[frozenset((0, 1))]
    records = []
    for g in range(1 << len(edges)):
        yes = any(g & c == c for c in masks)
        a = any(g & c == c for c, _ in reps)
        b = all(g & t != g for _, t in reps)
        assert a <= yes <= b
        records.append((g.bit_count(), yes, a, b, int(bool(g & signal))))
    return records


def full_windows(records):
    # Arbitrary initial rank table, clipped at two ranks. Only
    # endpoint programming is needed to realize the complete list.
    count = joins = 0
    for d in range(1, 8):
        merged = []
        for a in range(3, 10-d+1):
            keys = set()
            for wt, yes, pos, nec, color in records:
                if a <= wt < a+d:
                    t = wt-a
                    r = int(wt >= 6)
                    if pos:
                        r = 1 if t else color
                    if not nec:
                        r = color if t == d-1 else 0
                    keys.add((r, int(yes)))
            assert sorted(keys) == list(product(range(2), repeat=2))
            if (a-3) % d == 0:
                merged.extend(y for _, y in sorted(keys))
            count += 1
        falls = sum(y > z for y, z in zip(merged, merged[1:]))
        assert 1+falls == 2*(7//d)
        joins += 7//d-1
    return count, joins


if __name__ == '__main__':
    tests = layers = 0
    for u in range(8, 41):
        for p in range(min(6, (u-4)//4)+1):
            for sigma in product(range(2), repeat=p):
                layers += witnesses(u, sigma)[0]
                tests += 1
    print('patterns, mixed weights per pattern summed', tests, layers)
    data = exhaust()
    print('tiny graphs, windows, joins', len(data), *full_windows(data))
    print('joint rows, full pairs, partial pairs', *nested())
