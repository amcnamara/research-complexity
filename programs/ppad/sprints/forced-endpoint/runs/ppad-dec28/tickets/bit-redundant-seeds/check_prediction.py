"""Finite checks for the two adaptive predictions and colour assignments."""
from collections import Counter
from itertools import combinations, product


def adaptive():
    # Three parity fields of four bits. One direct probe outside the
    # counted cost, two adaptive affine requests. Sides AB and BC overlap.
    histories = hits = charges = misses = 0
    for side in range(3):
        for setup in range(2):
            total = Counter()
            for x in range(4096):
                bit = lambda i: (x >> i) & 1
                rhs = sum(((x >> (4*j)) & 15).bit_count() % 2 << j for j in range(3))
                initial = (1 << (4*side + 3)) if setup else 0
                # The setup omits the direct bit. A probe made by a
                # proposal can repeat observations of setup or of a prior call.
                start = bit(4*side+3) if setup else 1
                direct = bit((4*side+start+1) % 12)
                i = (4*side+start) % 12
                j = (i+4+bit(i)) % 12
                k = (j+4+bit(j)) % 12
                value = bit(i) ^ bit(j) ^ bit(k)
                path = (1 << i) | (1 << j) | (1 << k)
                # F(0)=0, F(1)=value. Track all random evaluations,
                # including those with repeated labels and directions.
                weights = Counter()
                for h, l, p, q in product(range(2), repeat=4):
                    z = direct ^ start
                    first = (z ^ h, z ^ l, z ^ h ^ l)
                    reply = (sum(first) % 2) * value
                    assert reply == z * value
                    z2 = reply ^ first[0] ^ direct
                    last = (z2 ^ p, z2 ^ q, z2 ^ p ^ q)
                    assert (sum(last) % 2)*value == z2*value
                    times = sum(first+last)
                    for mask in (0xff, 0xff0, 0xfff):
                        cost = (mask & initial).bit_count()+times*(mask & path).bit_count()
                        weights[mask] += cost
                        hit = cost >= (3 if mask == 0xfff else 2)
                        total[(rhs,mask)] += hit
                        if mask == 0xfff:
                            hits += hit
                            misses += not hit
                    histories += 1
                for mask, weight in weights.items():
                    expected = (mask & initial).bit_count()+3*(mask & path).bit_count()
                    assert weight == 16*expected
                    charges += 1
            for rhs in range(8):
                assert total[(rhs,0xfff)] == total[(0,0xfff)]
                assert total[(rhs,0xff)] == total[(rhs & 4,0xff)]
                assert total[(rhs,0xff0)] == total[(rhs & 1,0xff0)]
                assert total[(rhs,0xfff)] <= total[(rhs,0xff)]+total[(rhs,0xff0)]
    assert hits and misses
    return histories, hits, misses, charges


def colouring():
    # Two positions per colour. Each coordinate has four possible pins,
    # using distinct colours. Check all truth tables on at most two pins.
    palettes = functions = pairs = 0
    for pins in product(*[(j,j+4) for j in range(4)]):
        seen = {}
        palettes += 1
        for i,j in combinations(pins,2):
            for table in range(16):
                def f(z):
                    return (table >> (((z >> i) & 1)+2*((z >> j) & 1))) & 1
                trace = tuple(f(v*17) for v in range(16))
                full = tuple(f(v) for v in range(256))
                assert seen.setdefault(trace,full) == full
                functions += 1
        for t,u in combinations(seen,2):
            assert seen[t] != seen[u]
            assert sum(a != b for a,b in zip(seen[t],seen[u])) * 7 >= 256
            pairs += 1
    return palettes, functions, pairs


if __name__ == "__main__":
    print("histories, hits, misses, charges", adaptive())
    print("palettes, tables, pairs", colouring())
