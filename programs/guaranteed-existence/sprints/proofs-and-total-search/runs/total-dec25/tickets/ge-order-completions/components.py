"""Complete character tables, source corrections and direct deletion on small cubes."""
from itertools import combinations, permutations
from math import factorial

from completions import bits, character, covered, walsh


def parts(m, index, mask):
    blocks = [{i} for i in range(m)]
    for (x, y), edge in index.items():
        if mask & edge and blocks[x] != blocks[y]:
            g = blocks[x] | blocks[y]
            for i in g:
                blocks[i] = g
    for i, block in enumerate(blocks):
        if i == min(block) and len(block) > 1:
            yield len(block), sum(index[x, y] & mask for x, y in combinations(sorted(block), 2))


def verify(m, width):
    # k=1. Scale moments by m!^2 so that the disjoint factors are integral.
    assert width == 3 and m in (5, 6)
    V = tuple(range(m))
    index = bits(m)
    n = 1 << len(index)
    scale = factorial(m)
    fixed = covered(m, 1, width)
    star = [character(((i, j) for j in V if j != i), index) for i in V]
    uniform = [0]*n
    for pos in permutations(V):
        uniform[sum(bit for (i, j), bit in index.items() if pos[i] > pos[j])] += 1
    walsh(uniform)

    # The only nonzero small connected factors here have three vertices.
    first = []
    for mask in range(n):
        small, large = [], 0
        for size, part in parts(m, index, mask):
            if size <= width:
                small.append(part)
            else:
                large |= part
        num = scale*fixed.get(large, 0)
        for h in small:
            num *= uniform[h]
        den = scale**len(small)
        assert num % den == 0
        first.append(num//den)
    assert all(first[h] == scale*v for h, v in fixed.items())

    second = first.copy()
    rewrites = changes = 0
    for i, (edges, losses) in enumerate(star):
        for f in range(n):
            if f & edges or f == 0:
                continue
            target = f | edges
            if any(target & row == row for j, (row, _) in enumerate(star) if j != i):
                continue
            assert target not in fixed
            total = 0
            sub = edges
            while sub:
                sub = (sub-1) & edges
                total += first[f | sub] * (-1)**((sub & losses).bit_count())
            second[target] = -total * (-1)**losses.bit_count()
            changes += second[target] != first[target]
            rewrites += 1
    assert all(second[h] == scale*v for h, v in fixed.items())

    tri = character(((0, 1), (1, 2), (2, 0)), index)
    outer = sum(index[e] for e in combinations(V[3:], 2))
    for stage, table in enumerate((first, second)):
        weights = table.copy()
        walsh(weights)
        # Read every tournament directly, distinguishing every orientation
        # on the vertices outside the triangle and every choice of source.
        before, after = {}, {}
        mass = 0
        for x, weight in enumerate(weights):
            keep = all(x & h != loss for h, loss in star)
            if keep:
                mass += weight
            if (x & tri[0]) != tri[1]:
                continue
            b = x & outer
            before[b] = before.get(b, 0)+weight
            after[b] = after.get(b, 0)+int(keep)*weight
        assert mass == n*scale**2
        assert not any(before.values())
        assert len(after) == 1 << outer.bit_count()
        if stage == 1:
            assert not any(after.values())
        print("labels, stage, orientations, nonzero after", m, stage+1, len(after),
              sum(v != 0 for v in after.values()))
    print("vertices, tournaments, prescribed, actually changed", m, n, rewrites, changes)
    assert changes


if __name__ == "__main__":
    verify(5, 3)
    verify(6, 3)
