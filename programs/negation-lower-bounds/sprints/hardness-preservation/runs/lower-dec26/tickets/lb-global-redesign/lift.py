"""Finite checks of the circuit identities and the HC prefix projection."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def check_guard():
    cases = false_without_guard = 0
    for n in range(1, 8):
        d = 1
        h = 10*(n+1)*d
        m = 16*(n+1)*d
        for k in range(n+1):
            for raw in range(m+1):
                for canonical in range(max(0, raw-2*d), min(m, raw+2*d)+1):
                    correct = canonical+4*d*k >= h
                    for other in (0, 1):
                        # The two extreme values bound every setting off the layer.
                        slice_bits = [correct if w == k else other for w in range(n+1)]
                        result = any(slice_bits[w] and raw+4*d*w+2*d >= h for w in range(k+1))
                        assert result == correct
                        false_without_guard += any(slice_bits[:k+1]) and not correct
                        cases += 1
    print("Guard cases, false positives without guard", cases, false_without_guard)
    assert false_without_guard > 0


def labels(v):
    pairs = list(combinations(range(v), 2))
    idx = {e: i for i, e in enumerate(pairs)}
    mappings = [[idx[tuple(sorted((perm[a], perm[b])))] for a, b in pairs]
                for perm in permutations(range(v))]
    return pairs, mappings


def check_prefix(v):
    # Inspect all assignment tuples using distinct second coordinates.
    # Each full clique in the association graph must be such a tuple.
    pairs, mappings = labels(v)
    n = len(pairs)
    big_v = 2*(v*v-v)
    add = v*v-2*v
    assert big_v == 4*n and big_v//2 - add == v
    total = 0
    for g in range(1 << n):
        x = tuple((g >> i) & 1 for i in range(n))
        orbit = [tuple(x[j] for j in t) for t in mappings]
        target = ()
        viable = mappings
        for i in range(n):
            # For each allowed tuple inspect the new constrained pair.
            # Earlier constraints were intersected at their own positions.
            pass_zero = [t for t in viable if not x[t[i]]]
            bit = int(not pass_zero)
            target += (bit,)
            viable = [t for t in viable if x[t[i]] == bit]
            assert viable
            assert bool(pass_zero) == any(y[:i+1] == target[:i]+(0,) for y in orbit)
            total += 1
        assert target == min(orbit)
    print("Order and prefix bits checked", v, total)


def check_control():
    # The group swaps the first two coordinates. The canonical orientation
    # reverses with z, the third coordinate. R = x, F = z.
    for d in (1, 4, 17, 257):
        m = 64*d
        def count(x, y):
            return (m//2+1)*x+(m//2-1)*y

        def canon(x, y, z):
            a, b = sorted((x, y), reverse=not z)
            return count(a, b)

        def raised(x, y, z):
            return canon(x, y, z)+4*d*(x+y+z) >= 40*d

        assert canon(1, 0, 0) >= m//2 > canon(1, 0, 1)
        for a, b in product(product((0, 1), repeat=3), repeat=2):
            if all(x <= y for x, y in zip(a, b)):
                assert raised(*a) <= raised(*b)
    print("Unshifted failures repaired", 4)


def check_table():
    # Evaluate the positive formula on all four-vertex graphs. The canonical
    # map is represented here by its small truth table on dual rails.
    v = 4
    pairs, mappings = labels(v)
    n = len(pairs)
    xs = list(product((0, 1), repeat=n))
    orbit = {x: [tuple(x[i] for i in a) for a in mappings] for x in xs}
    rep = {x: min(orbit[x]) for x in xs}
    d = len(mappings)
    m = 16*(n+1)*d
    h = 10*(n+1)*d
    # Repeat all permutations, then substitute identity for one full batch.
    def empirical(x):
        dist = Counter(orbit[x])
        dist = Counter({y: (m//d-1)*j for y, j in dist.items()})
        dist[x] += d
        return dist

    def local_rails(x, w):
        neg = [sum(x)-b >= w for b in x]
        active = [rep[y] for y in xs if all(x[j] if b else neg[j] for j, b in enumerate(y))]
        return tuple(int(any(y[j] for y in active)) for j in range(n))

    def score(x):
        # Rank is the degree of the first vertex. The control target is triangle.
        edges = {p for p, b in zip(pairs, x) if b}
        f = any(set(combinations(tri, 2)) <= edges for tri in combinations(range(v), 3))
        return 2*sum(x[:v-1])+int(f)

    t = 2*v-1
    counts = {x: [sum(cnt for y, cnt in empirical(x).items() if score(y) >= i)
                  for i in range(1, t+1)] for x in xs}
    rebuilt = {}
    for x in xs:
        k = sum(x)
        local = [local_rails(x, w) for w in range(n+1)]
        assert local[k] == rep[x]
        bits = []
        for i, raw in enumerate(counts[x]):
            c = counts[rep[x]][i]
            assert abs(c-raw) <= 2*d
            bit = any(k >= w and raw+4*d*w+2*d >= h and counts[local[w]][i]+4*d*w >= h
                      for w in range(n+1))
            assert bit == (c+4*d*k >= h)
            bits.append(bit)
        assert bits == sorted(bits, reverse=True)
        assert sum(bits) % 2 == score(x) % 2
        rebuilt[x] = sum(bits)
    for x in xs:
        assert {rebuilt[y] for y in orbit[x]} == {rebuilt[x]}
        for y in xs:
            if all(a <= b for a, b in zip(x, y)):
                assert rebuilt[x] <= rebuilt[y]
    print("Whole-cube scores and cuts", len(xs), len(xs)*t)


if __name__ == "__main__":
    check_guard()
    for order in range(2, 6):
        check_prefix(order)
    check_control()
    check_table()
