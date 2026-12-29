"""Finite legal-name checks over GF(16). No growing-parameter claims."""
from itertools import combinations, combinations_with_replacement, product
from random import Random
from palette import mul


def power(x, n):
    u = 1
    for _ in range(n):
        u = mul(u, x)
    return u


def encode(xs, offset):
    value = 0
    for i in xs:
        value = value * 16 + i
    for i, j in combinations(xs, 2):
        value = value * 16 + mul(i, j)
    return value ^ offset


def line(u, s, v, offset):
    step = [1] + [power(s, 3**i) for i in range(len(u) - 1)]
    return encode([a ^ mul(v, b) for a, b in zip(u, step)], offset)


def check_lines():
    count = bad = tests = 0
    rng = Random(37)
    for size in (2, 3, 4):
        bits = 4 * (size + size * (size - 1) // 2)
        offset = (1 << (bits - 4 * size)) - 1
        for i in range(16):
            u = [i, 15-i] + [rng.randrange(16) for _ in range(size-2)]
            center = encode(u, offset)
            matrices = []
            before = bad
            for s in range(16):
                names = [line(u, s, v, offset) for v in range(16)]
                assert names[0] == center and len(set(names)) == 16
                if min(names) < 1 << (bits-8):
                    bad += 1
                cols = [names[1 << j] ^ center for j in range(4)]
                for v, word in enumerate(names):
                    expected = center
                    for j in range(4):
                        if v & (1 << j):
                            expected ^= cols[j]
                    assert word == expected
                matrices.append(cols)
                count += 1
            assert bad-before == int(i != 0)
            if size == 2:
                masks = range(1, 1 << bits)
            else:
                masks = [rng.randrange(1, 1 << bits) for _ in range(4095)]
            for mask in masks:
                zero = sum(all(bin(x & mask).count("1") % 2 == 0 for x in cols)
                           for cols in matrices)
                assert zero <= 2 * 3**(size-2)
                tests += 1
    return count, bad, tests


def check_owners():
    # Include identifiers first colliding at evaluation points 0 and 1.
    labels = [(0, 0, 0), (0, 1, 1), (1, 1, 0)]
    for t in range(16):
        hashes = [a ^ mul(t, b ^ mul(c, t)) for a, b, c in labels]
        if len(set(hashes)) == 3:
            break
    assert t >= 2
    outcomes = {tuple((a ^ mul(x, b ^ mul(c, x))) >> 2 for x in hashes)
                for a, b, c in product(range(16), repeat=3)}
    assert len(outcomes) == 64
    return len(outcomes)


if __name__ == "__main__":
    for r in range(2, 65):
        es = [0] + [3**j for j in range(r-1)]
        sums = [i+j for i, j in combinations_with_replacement(es, 2)]
        assert len(sums) == len(set(sums))
    print("lines, rejected slopes, masks", check_lines())
    print("ordered owners", check_owners())
