"""Finite checks for exceptional.md. No external inputs or dependencies."""
from itertools import combinations, product
from math import comb


def groups(n):
    """One star intersected with at most two binary tests on the other end."""
    digits = (n - 1).bit_length()
    edges = list(combinations(range(n), 2))
    masks = set()
    for v in range(n):
        for i, j in combinations(range(digits), 2):
            for a, b in product(range(2), repeat=2):
                masks.add(sum(1 << k for k, edge in enumerate(edges) if v in edge
                              and (sum(edge) - v) >> i & 1 == a
                              and (sum(edge) - v) >> j & 1 == b))
    return edges, sorted(masks - {0})


def proposal(z, guard, h):
    if z & guard:
        return z
    for _ in range(h):
        z &= z - 1
    return z


def cover(n):
    edges, guards = groups(n)
    stars = [sum(1 << j for j, edge in enumerate(edges) if i in edge)
             for i in range(n)]
    size = 1 << len(edges)
    hits = pairs = 0
    for y in range(size):
        if any((y & star).bit_count() > 2 for star in stars):
            continue
        choices = {}
        for j in range(len(edges)):
            e = 1 << j
            if not y & e:
                choices[e] = next(G for G in guards if G & e and not G & y)
                hits += 1
        for x in range(size):
            diff = x & ~y
            d = y.bit_count() - x.bit_count()
            if diff and d > 0:
                G = choices[diff & -diff]
                u, v = proposal(x, G, d), proposal(y, G, d)
                assert u == x and v & ~y == 0 and v.bit_count() == x.bit_count()
                pairs += 1
    return len(guards), hits, pairs


def losses(bits):
    trials = spikes = 0
    for h in range(1, bits + 1):
        for G in range(1 << bits):
            values = [proposal(z, G, h) for z in range(1 << bits)]
            for z, u in enumerate(values):
                es = [1 << i for i in range(bits) if z >> i & 1]
                large = 0
                s = 0
                for e in es:
                    v = values[z ^ e]
                    assert not v & ~u
                    loss = (u ^ v).bit_count()
                    if loss > 1:
                        assert z & G == e
                        large += 1
                    assert loss <= h + 1
                    s += loss
                    trials += 1
                assert large <= 1 and s <= min(2 * len(es), len(es) + h)
                spikes += large
    return trials, spikes


def directions():
    # For a cycle with every possible break, each site can mark one edge.
    cases = 0
    for m in range(13, 21):
        n = 7 * m
        g = comb(n, 2).bit_length()
        M = m - ((m - g) % 2)
        a = (M - g) // 2
        for b in range(1, g):
            for c in range(g - b):
                r = (g - b - c + 1) // 2
                D = g - 1 + b
                p = a + g
                # Double count the marked r-sets avoided by the partner.
                L = min(D, p)
                total = sum(comb(L, j) * comb(p - L, g - j) * comb(j, r)
                            for j in range(r, min(L, g) + 1))
                assert total == comb(L, r) * comb(p - r, a)
                assert total * p**r <= comb(D, r) * comb(p, a) * g**r
                cases += 3 * m
    return cases


if __name__ == "__main__":
    print("guards, missing edges, ordered pairs", cover(5))
    print("single deletions, exceptional deletions", losses(7))
    print("parameter and cycle-edge cases", directions())
