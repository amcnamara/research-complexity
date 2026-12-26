"""Finite controls for exceptional inputs and clamped scores."""
from itertools import combinations, product
from math import comb


def no_shape(u, singles):
    b = (u+1)//2
    triples = u-2*(b-1)+singles
    sizes = [1]*singles + [3]*triples + [2]*(b-1-singles-triples)
    assert len(sizes) == b-1 and sum(sizes) == u
    total = comb(u, 2)-sum(comb(t, 2) for t in sizes)
    assert total == comb(u, 2)-(2*u-3*b+3)-singles
    if singles == 1:
        assert sum(t % 2 for t in sizes) > u % 2
    if singles == 2:
        bins = [set() for _ in range(6)]
        next_bin = 0
        for label, size in enumerate(sizes[2:]):
            for _ in range(size):
                assert label not in bins[next_bin]
                bins[next_bin].add(label)
                next_bin = (next_bin+1) % len(bins)
        required = 2*u-3 + sum(comb(len(group), 2) for group in bins)
        assert required <= comb(b, 2)
    return total


def checks():
    covered = 0
    for u in range(44, 255):
        b = (u+1)//2
        top = no_shape(u, 0)
        assert no_shape(u, 1) == top-1 and no_shape(u, 2) == top-2
        covered += top-comb(b, 2)+1
    cells = 0
    for v in (4096, 4097, 8194, 8195):
        B, u = (v+1)//2, v//128
        b = (u+1)//2
        sides = (B, v-B)
        blocks = {(i, j): (size+j)//2
                  for i, size in enumerate(sides) for j in (0, 1)}
        edges = sum(comb(t, 2) for t in sides) + sum(
            blocks[0, j]*blocks[1, j] for j in (0, 1))
        assert edges-v//2 > 2*comb(v, 2)//3 + 4
        # Every collection of cells touched by a large clique has
        # too few positions for the entire joined core.
        for k in range(1, 5):
            for used in combinations(blocks, k):
                def near(x):
                    return all(i == x[0] or j == x[1] for i, j in used)
                if not all(near(c) for c in used) or sum(blocks[c] for c in used) < B-b-8:
                    continue
                assert sum(blocks[c] for c in blocks if near(c)) < B-b+u-8
                cells += 1
    ranks = 0
    for d in range(1, 14):
        for i, j, cy, cz in product(range(d), range(d), range(d+3), range(d+3)):
            if i > j:
                continue
            for y, z in product((i+1, min(i+1, cy)), (j+2, max(j+2, cz))):
                assert 0 < max(i+1, cy) and min(j+2, cz) < d+2
                assert y < d+2 and z > 0 and 2*y+1 < 2*z
                ranks += 1
    print("mixed weights, qualifying cell sets, rank cases", covered, cells, ranks)


if __name__ == "__main__":
    checks()
