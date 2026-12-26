"""Two-weight obstruction and uniform prefixes conditioned only at the end."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial

V = 7
edges = list(combinations(range(V), 2))
bits = {e: 1 << i for i, e in enumerate(edges)}
cliques = [sum(bits[e] for e in combinations(S, 2)) for S in combinations(range(V), 4)]
stars = [sum(bits[e] for e in edges if i in e) for i in range(V)]


def yes(g):
    return any(g & t == t for t in cliques)


def universal(g):
    return any(g & t == t for t in stars)


def layer(r):
    ans = {False: set(), True: set()}
    for s in combinations(bits.values(), r):
        g = sum(s)
        if not yes(g):
            ans[universal(g)].add(g)
    return ans


def obstruction():
    lo = layer(10)
    hi = layer(11)
    assert lo[True] and hi[False]  # zero gap separately
    pairs = Counter()
    for flag, graphs in lo.items():
        for g in graphs:
            for bit in bits.values():
                if bit & g:
                    continue
                h = g | bit
                if h in hi[True]:
                    tag = True
                elif h in hi[False]:
                    tag = False
                else:
                    continue
                pairs[flag, tag] += 1
                assert int(not flag) + int(tag) >= 1
    assert len(pairs) == 3 and pairs[True, False] == 0
    print("two exceptional no counts", len(lo[True]), len(hi[False]), "arcs", dict(pairs))


def prefixes():
    free = [bits[e] for e in edges if e[1] >= 5]
    fixed = sum(bits[e] for e in edges if e[0] < 2 and e[1] < 5)
    data = [bits[e] for e in edges if 2 <= e[0] and e[1] < 5]
    outside = [t for t in cliques if t & sum(free)]
    safe = bad = compared = 0
    for z in range(4):
        for sub in combinations(data, z):
            g = fixed | sum(sub)
            a = 10 - g.bit_count()
            m = a+2
            population = comb(len(free), m)*comb(m, 2)*factorial(2)
            freq = [Counter() for _ in range(3)]
            total = 0
            for top in combinations(free, m):
                for i, j in permutations(top, 2):
                    path = (g+sum(top)-i-j, g+sum(top)-j, g+sum(top))
                    if any(t & path[-1] == t for t in outside):
                        bad += 1
                        continue
                    total += 1
                    for off, u in enumerate(path):
                        assert yes(u) == (z >= 1) and u.bit_count() == 10 + off
                        freq[off][u] += 1
            assert 0 < total <= population
            for off, bucket in enumerate(freq):
                for number in bucket.values():
                    assert number*comb(len(free), a+off) <= population
                    compared += 1
            safe += total
    print("safe, unsafe nested prefixes, mass tests", safe, bad, compared)


if __name__ == "__main__":
    prefixes()
    obstruction()
