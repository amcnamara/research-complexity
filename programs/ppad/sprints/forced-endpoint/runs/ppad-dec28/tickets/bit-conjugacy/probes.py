"""Finite checks of conjugation on synthetic proposals. Run with Python 3.12+."""
from collections import Counter
from itertools import combinations, permutations, product


def inverse(h):
    assert sorted(h) == list(range(len(h)))
    g = [0] * len(h)
    for x, y in enumerate(h):
        g[y] = x
    return g


def conjugate(h, g, f):
    return [h[f[x]] for x in g]


def locality(f):
    """Maximum number of essential inputs over the rows of a vector map."""
    m = len(f).bit_length() - 1
    support = [0] * m
    for i in range(m):
        changed = 0
        for x in range(len(f)):
            changed |= f[x] ^ f[x ^ (1 << i)]
        for j in range(m):
            support[j] += (changed >> j) & 1
    return max(support)


def source(s, p):
    return p[0] == 0 and s[0] != 0 and p[s[0]] == 0


def edges(s, p):
    return {(x, y) for x, y in enumerate(s) if p[y] == x}


def answers(s, p):
    return {x for x in range(1, len(s)) if (p[s[x]] == x) != (s[p[x]] == x)}


def controls():
    for arcs, expected in [
        ([(0, 1)], {1}),
        ([(0, 4), (5, 6)], {4, 5, 6}),
        ([(0, 1), (2, 4), (4, 2)], {1}),
        ([(0, 4), (1, 2)], {4, 1, 2}),
        ([(0, 1), (2, 4)], {1, 2, 4}),
    ]:
        s, p = list(range(8)), list(range(8))
        for x, y in arcs:
            s[x], p[y] = y, x
        s[7] = p[7] = 0  # isolated vertex
        assert source(s, p) and answers(s, p) == expected
        for h in renamings():
            g = inverse(h)
            ss, pp = (conjugate(h, g, f) for f in (s, p))
            assert source(ss, pp)
            assert edges(ss, pp) == {(h[x], h[y]) for x, y in edges(s, p)}
            assert answers(ss, pp) == {h[x] for x in expected}
        if expected == {4, 5, 6}:
            # c <- c XOR low bit. The distinguished path stays put.
            h = [x ^ ((x & 1) << 2) for x in range(8)]
            ss, pp = (conjugate(h, h, f) for f in (s, p))
            assert source(ss, pp) and answers(ss, pp) == {4, 1, 6}
    # Colour preserved, origin moved. P' is constant 1.
    h = [x ^ 1 for x in range(8)]
    assert not source(conjugate(h, h, [4] * 8), conjugate(h, h, [0] * 8))


def renamings():
    for blue in permutations(range(1, 4)):
        for red in permutations(range(4, 8)):
            yield (0,) + blue + red


def rows(m, k):
    # All functions on each k-subset, including smaller supports.
    result = set()
    for indices in combinations(range(m), k):
        keys = [sum(((x >> j) & 1) << i for i, j in enumerate(indices))
                for x in range(1 << m)]
        for table in range(1 << (1 << k)):
            result.add(tuple((table >> q) & 1 for q in keys))
    return sorted(result)


def probe_max(h, inputs):
    g = inverse(h)
    bound = 0
    for a, b, c in product(inputs, repeat=3):
        f = [4 * i + 2 * j + k for i, j, k in zip(a, b, c)]
        if f[0] == 0 and 0 not in f[1:]:
            continue
        bound = max(bound, locality(conjugate(h, g, f)))
        if bound == 3:
            break
    return bound


def small_cube():
    for k in (1, 2):
        inputs = rows(3, k)
        counts = Counter()
        for h in renamings():
            value = probe_max(h, inputs)
            g = inverse(h)
            star = [x ^ (3 if x & 4 else 0) for x in range(8)]
            if locality(h) == 1:
                expected = k
            elif k == 1 and locality([star[y] for y in g]) == 1:
                expected = 2
            else:
                expected = 3
            assert value == expected, (k, h, value, expected)
            counts[value] += 1
        print(f"m=3 K={k} maximum locality on one-edge probes: {dict(sorted(counts.items()))}")


def chains():
    for m in range(3, 10):
        # MSB is colour. On payload take a leading copy and adjacent differences.
        mask = (1 << (m - 1)) - 1
        h = [x ^ ((x & mask) >> 1) for x in range(1 << m)]
        g = inverse(h)
        assert locality(h) == 2 and locality(g) == m - 1
        red = 1 << (m - 1)
        # Taking the bottom bit after g sees the entire payload.
        s = [red | (x & 1) for x in range(1 << m)]
        # In the other direction keep alternating differences before summing.
        alt = sum(1 << i for i in range(0, m - 1, 2))
        t = [red | (x & alt) for x in range(1 << m)]
        for a, b, f in [(h, g, s), (g, h, t)]:
            assert edges(f, [0] * len(f)) == {(0, red)}
            assert locality(f) == 1
            assert locality(conjugate(a, b, f)) == m - 1


def single_shear():
    # Toggle the low bit by the colour. Two disjoint K-blocks avoid colour.
    for k in range(2, 5):
        m = 2 * k + 1
        h = [x ^ (x >> (m - 1)) for x in range(1 << m)]
        mask = (1 << k) - 1
        s = [(int(x & mask == 0) << (m - 1)) | int((x >> k) & mask == 0)
             for x in range(1 << m)]
        assert locality(s) == k and source(s, [0] * len(s))
        assert locality(conjugate(h, h, s)) == m


if __name__ == "__main__":
    controls()
    small_cube()
    chains()
    single_shear()
    print("Controls, both chain directions and the saturation tests passed.")
