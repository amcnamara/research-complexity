"""Small exhaustive checks for cycles.md and contraction.md (standard library)."""
from itertools import combinations, product
from math import log2
from collections import Counter


def other(x):
    return tuple(1 - i if i in (0, 1) else -1 for i in x)


def extends(x, y):
    return all(a == -1 or a == b for a, b in zip(x, y))


states = [x for x in product((-1, 0, 1), repeat=3) if 0 in x and 1 in x]
pairs = [s for s in states if -1 in s]
triples = [s for s in states if -1 not in s]
steps = [(x, y) for x in pairs for y in triples if extends(x, y)]
assert len(states) == len(steps) == 12 and len(pairs) == len(triples) == 6
assert all(sum(s in step for step in steps) == 2 for s in states)
seen = {states[0]}
for _ in states:
    seen |= {s for step in steps if seen.intersection(step) for s in step}
assert seen == set(states)
# Every nonconstant binary function changes on at least two extensions.
masks = [dict(zip(states, b)) for b in product((0, 1), repeat=12) if len(set(b)) == 2]
assert min(sum(f[x] != f[y] for x, y in steps) for f in masks) == 2
print("state cycle:", len(steps), "extensions,", len(masks), "nonconstant binary masks")


def fiber(s):
    return [i for i, bit in enumerate(s) if bit != -1]


def socket(a, b, c):
    # One fixed full exterior table, with bits 0,1,1. The fourth affine
    # point in this reduced two-bit block is tested below as well.
    return frozenset((i, j, z) for i in fiber(a) for j in fiber(b) for z in range(3)
                     if a[i] ^ b[j] ^ (z != 0) == c)


def raw(x):
    return tuple(socket(x[i - 1], x[i], i == 0) for i in range(3))


def gauge(x):
    # Deliberately use the other domains to choose a side.
    y = tuple(other(e) for e in x)
    return int(x > y) ^ int(sum(len(fiber(e)) for e in x) == 7)


def entropy(values):
    a = Counter(values)
    n = sum(a.values())
    return sum((m / n) * log2(n / m) for m in a.values())


def readout(x):
    t = gauge(x)
    return {i for i in fiber(x[0]) if x[0][i] ^ t}


orbits = {}
for x in product(states, repeat=3):
    y = tuple(other(e) for e in x)
    assert raw(x) == raw(y) and gauge(x) != gauge(y)
    assert readout(x) == readout(y)
    assert orbits.setdefault(raw(x), readout(x)) == readout(x)
hy = entropy(gauge(x) for x in product(states, repeat=3))
cost, drops = 0, 0
for i in range(3):
    for u, v in product(states, repeat=2):
        def insert(t):
            z = [u, v]
            z.insert(i, t)
            return tuple(z)
        cost += entropy(gauge(insert(t)) for t in states) / 144
        for old, new in steps:
            x, y = insert(old), insert(new)
            assert all(l <= r for l, r in zip(raw(x), raw(y)))
            assert bool(readout(x) - readout(y)) == (gauge(x) != gauge(y))
            drops += int(gauge(x) != gauge(y))
assert abs(hy - 1) < 1e-10 and hy <= cost + 1e-10
assert 12 * log2(12) * (drops / (12 * 144)) >= hy
print("raw triangle orbits:", len(orbits), "single-step drops:", drops, "of", 3 * 144 * 12)


def hull(rows):
    # Each of the three reduced labels is 0,1,2. XOR gives odd sums.
    base = next(iter(rows))
    a = {base}
    for r in rows:
        a |= {tuple(i ^ j ^ k for i, j, k in zip(t, base, r)) for t in a}
    return a


relations = {}
for u, v, c in product(states, states, (0, 1)):
    a = hull(socket(u, v, c))
    assert len(a) == 2 ** (len(fiber(u)) + len(fiber(v)) - 1)
    assert {i for i, _, _ in a} == (set(fiber(u)) if u in pairs else set(range(4)))
    assert {j for _, j, _ in a} == (set(fiber(v)) if v in pairs else set(range(4)))
    relations[u, v, c] = a


def projected(a, b, c):
    return {(r, s, t) for i, j, r in a for l, k, s in b if j == l
            for m, n, t in c if k == m and n == i}


tests = 0
for x in product(states, repeat=3):
    for charges in product((0, 1), repeat=3):
        result = projected(*(relations[x[i - 1], x[i], charges[i]] for i in range(3)))
        # On coordinates 0,1,2,3 the affine extension of (0,1,1) is (0,1,1,0).
        expect = {z for z in product(range(4), repeat=3)
                  if (sum(a in (1, 2) for a in z) + sum(charges)) % 2 == 0}
        assert result == expect
        tests += 1
print("three-site boundary projections:", tests)


def partitions(n):
    if n == 1:
        yield (0,)
    else:
        for a in partitions(n - 1):
            for i in range(max(a) + 2):
                yield a + (i,)


def even(edges, selected, n):
    return all(sum(b for e, b in zip(edges, selected) if v in e) % 2 == 0 for v in range(n))


# The triangular prism includes nontrivial contractions with parallel links.
edges = [(i, j) for i, j in combinations(range(6), 2) if i // 3 == j // 3 or j - i == 3]
cycles = [z for z in product((0, 1), repeat=len(edges)) if even(edges, z, 6)]
tests = 0
for a in partitions(6):
    crossing = [j for j, (u, v) in enumerate(edges) if a[u] != a[v]]
    internal = [j for j in range(len(edges)) if j not in crossing]
    blocks = list(range(6))
    for j in internal:
        u, v = edges[j]
        blocks = [blocks[u] if x == blocks[v] else x for x in blocks]
    image = {tuple(z[j] for j in crossing) for z in cycles}
    contracted = [tuple(blocks[i] for i in edges[j]) for j in crossing]
    assert image == {z for z in product((0, 1), repeat=len(crossing))
                     if even(contracted, z, 6)}
    assert len(image) == 2 ** (len(crossing) - len(set(blocks)) + 1)
    tests += 1
print("prism partitions:", tests)
