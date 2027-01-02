"""Signed sections at independent low digit backgrounds and energy ratios."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from random import Random

from walsh import cycles, sign
from window import reading


def test_code():
    R, m = 8, 3
    D = comb(3*R, 2)
    bits = list(product(range(2), repeat=2*m))
    data = {x: cycles.network(m, 2, x) for x in bits}
    possible = sorted(set.union(*(record[1] for record in data.values())))
    assert len(possible) == 7*m
    pool = range(5*m)
    edges = list(combinations([cycles.PIN, *pool, *range(2*R, 3*R)], 2))
    assert len(edges) == D
    block = (8*R**3).bit_length()
    q = 5
    low = q+(32*D*D*R**2-1).bit_length()
    width = low+(1+len(possible))*block
    top = cycles.edges({(cycles.PIN,): 3}, R)
    bottom = cycles.edges({(): 1}, R)
    bundles = {}
    for i, e in enumerate(possible):
        table = cycles.edges(cycles.bundle(e, pool), R)
        bundles[e] = {f: a << ((i+1)*block) for f, a in table.items()}
    rng = Random(1818)
    counts = [0, 0]
    for packed, copy in product((False, True), range(4)):
        plus = {e: (2*D << q)+rng.randrange(1 << q) for e in edges}
        minus = {e: (0 if packed else rng.randrange(1 << q)) for e in edges}
        background = {e: plus[e]-minus[e] for e in edges}
        word = {}
        for x, (parity, live, _, colors) in data.items():
            raw = []
            values = {}
            for e in edges:
                a = top.get(e, 0)+sum(bundles[f].get(e, 0) for f in live)
                c = bottom.get(e, 0)
                a, c = (a << low)+plus[e], (c << low)+minus[e]
                assert 0 <= c < a < 1 << width
                values[e] = a-c
                if packed:
                    raw.append("1"+format(a-c, f"0{width}b"))
                else:
                    raw.extend((format(a, f"0{width}b"), format(c, f"0{width}b")))
            loc = int("".join(raw), 2)
            word[x] = (loc ^ (loc >> 1)) if packed else loc
            if not parity:
                subset = {cycles.PIN} | {v for v in colors if colors[v] > 0}
                loss = reading(R, values, subset)
                noise = reading(R, background, subset)
                assert noise > 0 and loss < 0
                assert loss-noise == -(R*(R-1))**2 << low
                counts[0] += 1
        zero = bits[0]
        changes = [word[zero] ^ word[tuple(int(i == j) for i in range(2*m))]
                   for j in range(2*m)]
        assert all(changes) and all(not (a & c) for a, c in combinations(changes, 2))
        for x in bits:
            assert word[x] ^ word[zero] == sum(v for f, v in zip(x, changes) if f)
            counts[1] += 1
    return counts


def test_energy():
    count = 0
    for h in (1, 3, 8, 71, 2**79):
        n = 2*h*h
        large = Q(n-h+1, n*h)
        small = Q(1, h+1)
        ratio = small/large
        assert ratio <= Q(2*h, 2*h+1)
        for m in (2, 3, 4):
            size = 1 << m
            for side in (-1, 1):
                for power in (0, 1, 3, 8):
                    weights = {i: i**power for i in range(1, size)}
                    total = sum(weights.values())
                    ray = []
                    for z in range(size):
                        plus = Q(sum(v for i, v in weights.items() if sign(i, z) == side), total)
                        U, V = plus*large, (1-plus)*small
                        value = max(Q(0), (U-V)/(U+V))
                        assert value >= plus-ratio*(1-plus)
                        ray.append(value)
                        count += 1
                    assert sum(ray)/size >= Q(1, 4*h+2)
                    assert sum(v*v for v in ray)/size >= Q(1, (4*h+2)**2)
    return count


if __name__ == "__main__":
    print("Interior violations and literal words", test_code())
    print("Energy inequalities", test_energy())
