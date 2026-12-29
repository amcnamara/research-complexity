"""Adverse tests for local frames, short dependent paths and signed scores."""
from collections import Counter
from itertools import combinations, pairwise, product

from actions import group, inv, m, mul


def power(g, n):
    result = 0
    for _ in range(n):
        result = mul[result][g]
    return result


def conjugate(g, x):
    return mul[mul[g][x]][inv[g]]


def moved(x):
    return sum(v != i for i, v in enumerate(group[x]))


def caps():
    # All S5 local assignments for any even meridian in a global action.
    elements = range(120)
    even = {i for i, g in enumerate(group)
            if sum(a > b for a, b in combinations(g, 2)) % 2 == 0}
    table = Counter()
    for a, b in product(elements, repeat=2):
        h = power(a, 3)
        if h != power(b, 5):
            continue
        r = mul[inv[a]][power(b, 2)]
        if r not in even:
            continue
        assert a in even and b in even
        longitude = mul[h][inv[power(r, 15)]]
        if r == 0:
            assert a == b == 0
        if r == m:
            assert longitude in (0, r)
            table[longitude] += 1
            if longitude:
                assert len(set(power(b, j) for j in range(5))) == 5
    assert table == {0: 1, m: 8}
    possible = {inv[power(c, 15)] for c in even}
    assert possible == {g for g in even if power(g, 2) == 0}
    assert len(possible) == 16

    # Every local relabeling, even or odd. A connector transports the
    # meridian. After the four ports are identified in the two end disks,
    # the other connector must give the reverse transport.
    cent = [g for g in elements if conjugate(g, m) == m]
    tests = 0
    for p, q, z in product(elements, elements, cent):
        t = mul[mul[p][z]][inv[q]]
        left, right = conjugate(p, m), conjugate(q, m)
        assert conjugate(t, right) == left
        for x, y in product((0, left), (0, right)):
            value = mul[x][conjugate(t, inv[y])]
            assert moved(value) == 4*((x == 0) != (y == 0))
            tests += 1
        # Replacing only the return path by right times the old return
        # still identifies the meridians but corrupts the zero reading.
        bad_return = mul[right][inv[t]]
        assert conjugate(bad_return, left) == right
        assert moved(mul[t][bad_return]) == 4

    # A triangle, pendant edge and isolate, and a single isolated vertex.
    # For each product choice of local types try BOTH padding choices.
    for n, graph in [(5, [(0, 1), (1, 2), (2, 0), (2, 3)]), (1, [])]:
        readings = set()
        for bits in product((0, 1), repeat=n):
            passing = []
            for pad in [0, 1]:
                boundary = 0
                for k, bit in enumerate(bits+(pad,)):
                    x = m if bit else 0
                    boundary = mul[boundary][inv[x] if k % 2 else x]
                if mul[m][power(inv[boundary], 15)] == 0:
                    passing.append(pad)
            assert passing == [1 - sum(bits) % 2]
            assert any(bits) or passing == [1]
            x = [m if b else 0 for b in bits]
            readings.add(tuple(moved(v)//4 for v in x) +
                         tuple(moved(mul[x[i]][inv[x[j]]])//4 for i, j in graph))
        assert len(readings) == 2**n
    print("frame checks", tests, "independent return failures", tests//4)


def levels(i):
    # Disconnected levels, isolated terminals, non-surjective maps,
    # collapsed edges and projected walks longer than a single edge.
    sizes = [2**t for t in range(i+1)] + [2**i]
    first = [sum(sizes[:j]) for j in range(len(sizes))]
    active = [max(1, 3*n//4) for n in sizes]
    parent = {}
    pattern = [0, 0, 2, 1, 1, 2, 0, 2, 2, 1, 0, 1]
    for t in range(1, len(sizes)):
        for x in range(sizes[t]):
            y = min(3*(x//12)+pattern[x % 12], active[t-1]-1)
            if x >= active[t]:
                y = x*sizes[t-1]//sizes[t]
            parent[first[t]+x] = first[t-1]+y
    assert max(Counter(parent.values()).values()) <= 12
    assert len(parent) == sum(sizes)-1
    assert all(0 <= p < v for v, p in parent.items())
    edges = {(p, v) for v, p in parent.items()}
    counts = Counter(edges)
    lengths = Counter()
    for t in range(1, len(sizes)):
        limit = 6 if t == len(sizes)-1 else 1
        for x in range(active[t]):
            for y in range(x+1, min(active[t], x+limit+1)):
                a, b = first[t]+x, first[t]+y
                u, v = parent[a], parent[b]
                step = 1 if u <= v else -1
                walk = [a, *range(u, v+step, step), b]
                lengths[len(walk)-1] += 1
                assert len(walk) == len(set(walk)) <= 8
                assert (a, b) not in edges
                for p, q in pairwise(walk):
                    edge = tuple(sorted((p, q)))
                    assert edge in edges and edge[0] < first[t]
                    counts[edge] += 1
                edges.add((a, b))
                counts[a, b] += 1 + 2*(t == len(sizes)-1)
    degree = Counter(v for e in edges for v in e)
    assert max(degree.values()) <= 25
    assert sum(sizes) == 3*(2**i)-1
    if i >= 5:
        assert lengths[2] and max(lengths) > 4
    print("levels", i, "vertices", sum(sizes), "degree", max(degree.values()),
          "load", max(counts.values()), "path range", min(lengths, default=0),
          max(lengths, default=0))


def scores():
    checked, rows, ties = 0, 0, 0
    for n in range(1, 6):
        pairs = list(combinations(range(n), 2))
        subsets = range(1 << n)
        for mask in range(1 << len(pairs)):
            edges = [(a, b) for j, (a, b) in enumerate(pairs) if mask >> j & 1]
            stable = [u for u in subsets if not any((u >> a) & (u >> b) & 1 for a, b in edges)]
            opt = [max((i & w).bit_count() for i in stable) for w in subsets]
            best = [0]*len(subsets)
            for u in subsets:
                delete = penalty = 0
                for a, b in edges:
                    x, y = (u >> a) & 1, (u >> b) & 1
                    z = (x+y-(x ^ y))//2
                    if z:
                        delete |= 1 << a
                        penalty += z
                keep = u ^ delete
                residual = penalty - delete.bit_count()
                assert keep in stable and residual >= 0
                assert (penalty == 0) == (u in stable)
                for w in subsets:
                    signed = (u & w).bit_count() - penalty
                    assert signed == (keep & w).bit_count() - (delete & ~w).bit_count() - residual
                    best[w] = max(best[w], signed)
                    ties += bool(penalty and signed == opt[w])
                    rows += 1
            assert best == opt and opt[0] == 0
            checked += 1
    assert ties
    print("graphs", checked, "score evaluations", rows, "non-independent maximizers", ties)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    caps()
    for depth in (0, 1, 3, 5, 8, 12):
        levels(depth)
    scores()
