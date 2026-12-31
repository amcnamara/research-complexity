"""Exact Fourier test of the switch, using small blocks and a structured set of shifts."""
from itertools import combinations
from random import Random
from math import prod
from blocks import rank, signs

M = 63
B = 21
H = 3
K = 12


def rotate(x):
    # The order-three map (a,b) -> (b,a+b) on each pair of bits.
    a, b = x & 21, (x >> 1) & 21
    return b | ((a ^ b) << 1)


def generators():
    triples = [(x, rotate(x), rotate(rotate(x))) for x in range(1, 64)
               if x < min(rotate(x), rotate(rotate(x)))]
    assert sorted(sum(triples, ())) == list(range(1, 64))
    rng = Random(24)
    groups = []
    for _ in range(2):
        rng.shuffle(triples)
        columns = sum(triples, ())
        gens = [sum(((c >> i) & 1) << r for r, c in enumerate(columns)) for i in range(K//2)]
        shift = sum(rng.choice((0, 3, 5, 6)) << (3*i) for i in range(B))
        groups.append([shift] + gens)
    return groups


def orbit(basis):
    masks = [0]
    for mask in basis:
        assert all(((mask >> (3*i)) & 7).bit_count() % 2 == 0 for i in range(B))
        masks += [v ^ mask for v in masks]
    return masks


def check_selector():
    p, q = generators()
    space = orbit(p+q)
    assert len(set(space)) == len(space)
    dist = min(v.bit_count() for v in space[1:])
    assert dist > 2*H
    # Index the cube of independent parity values by a bit pattern.
    # The first K coordinates must all be positive to depart from copy zero.
    # Exact unnormalized Walsh sums check even the tiny coefficients.
    n = 1 << K
    for arm in range(4):
        values = [int(arm == (i//n if i % n == 0 else 0)) for i in range(4*n)]
        for bit in range(K+2):
            step = 1 << bit
            for i in range(4*n):
                if not i & step:
                    a, b = values[i], values[i+step]
                    values[i], values[i+step] = a+b, a-b
        assert values[0] == (4*n-3 if arm == 0 else 1)
        for i in range(1, 4*n):
            if i < n:
                assert values[i] == (-3 if arm == 0 else 1)
            else:
                assert values[i] == (-1)**((i//n & arm).bit_count())
    # Every translate of the first six generators still covers every free pattern.
    small = orbit(p[1:])
    for free_size in (1, 2):
        for free in combinations(range(M), free_size):
            bitset = sum(1 << i for i in free)
            assert len({v & bitset for v in small}) == 1 << free_size
    print("parity patterns", len(space), "minimum separation", dist,
          "free sets", M + M*(M-1)//2)


def test_space(offsets):
    # One output factor. All M output coordinates are independent copies.
    # Fourier coefficients of odd point-pair indicators are scaled by four.
    branches = []
    for offset in offsets:
        rows = {}
        for start in range(0, M, H):
            block = [(i + offset) % M for i in range(start, start+H)]
            for degree in (1, 3):
                for subset in combinations(range(H), degree):
                    idx = frozenset(block[k] for k in subset)
                    row = rows[idx] = [0]*(4*B)
                    for col, word in enumerate(signs(H-1)):
                        row[4*(start//H)+col] = prod(((1,)+word)[k] for k in subset)
        branches.append(rows)
    all_sets = set.union(*(set(rows) for rows in branches))
    mixed, plain = [], {}
    for idx in sorted(all_sets, key=lambda s: (len(s), sorted(s))):
        for a, b in signs(2):
            # The nonzero shifts in the first coset have coefficient row
            # (-3,1,1,1), minus the sum of the three contrasts at this index.
            weights = (4*(1 << K)-3, 1, 1, 1) if a == b == 1 else (1, a, b, a*b)
            row = [v*sign for branch, sign in zip(branches, weights)
                   for v in branch.get(idx, [0]*(4*B))]
            if (a, b) == (1, 1):
                plain[idx] = row
            else:
                mixed.append(row)
    kernel = mixed + [row for idx, row in plain.items() if len(idx)>1]
    # Every contrast is represented in every small free set by check_selector.
    # Test the extra unshifted terms for the singleton F={0}.
    local = mixed + [row for idx, row in plain.items() if len(idx)>1 and 0 in idx]
    dims = rank(mixed), rank(local), rank(kernel), rank(mixed + list(plain.values()))
    print("offsets", offsets, "contrasts, local, residual, all", dims, "per output")
    return dims


if __name__ == "__main__":
    assert __debug__
    check_selector()
    d = 16*B - M
    assert test_space((0, 1, 2, 0)) == (d, d, d, 16*B)
    assert test_space((0, 0, 0, 0)) == (d-B, d-B+1, d, 16*B)
