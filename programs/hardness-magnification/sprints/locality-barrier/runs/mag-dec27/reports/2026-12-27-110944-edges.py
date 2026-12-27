"""Finite tests of internal pairs and blind matched pairs, without MCSP."""
from itertools import combinations, product


def geometry(n=4):
    size = 1 << n
    edges = [(x, x | 1 << i) for x in range(size) for i in range(n)
             if not x >> i & 1]
    swaps = [(x, y) for x, y in combinations(range(size), 2)
             if x.bit_count() == y.bit_count() and (x ^ y).bit_count() == 2]
    independent = 0
    for mask in range(1 << size):
        def member(x):
            return mask >> x & 1
        e = sum(member(x) * member(y) for x, y in edges)
        s = sum(member(x) * member(y) for x, y in swaps)
        lower = [sum(member(y) for u, y in edges if u == x)
                 for x in range(size)]
        assert sum(v * (v-1) for v in lower) == 2 * s
        assert sum(lower) == sum(x.bit_count() * member(x) for x in range(size))
        assert e >= n * (mask.bit_count() - size // 2)
        if e == 0 and mask.bit_count() == size // 2:
            independent += 1
            assert s == size * n * (n-1) // 16
    assert independent == 2
    print("hidden sets", 1 << size, "maximum independent sets", independent)


def pairs():
    # Three parts, each pairing its four distinct first vertices.
    matchings = [((0, i), tuple(j for j in range(1, 4) if j != i))
                 for i in range(1, 4)]
    total = valid = parallel = cycles = 0
    for parts in product(matchings, repeat=3):
        for blind in range(64):
            total += 1
            edge = [(c, p) for c in range(3) for j, p in enumerate(parts[c])
                    if blind >> (2*c+j) & 1]
            # A collision uses at most one pair at each second part.
            syndrome = False
            rainbow = False
            for r in (1, 2, 3):
                for group in combinations(edge, r):
                    if len({c for c, p in group}) != r:
                        continue
                    odd = 0
                    for _, (x, y) in group:
                        odd ^= (1 << x) | (1 << y)
                    syndrome |= odd == 0
                    rainbow |= (r == 2 and group[0][1] == group[1][1])
                    rainbow |= (r == 3 and len(set(p for _, p in group)) == 3
                                and len({x for _, p in group for x in p}) == 3)
            assert rainbow == syndrome
            if not syndrome:
                valid += 1
                assert len(set(p for _, p in edge)) == len(edge)
            elif len(set(p for _, p in edge)) != len(edge):
                parallel += 1
            else:
                cycles += 1
    print("matchings and masks", total, "survive", valid, "parallel",
          parallel, "triangle only", cycles)


if __name__ == "__main__":
    geometry()
    pairs()
