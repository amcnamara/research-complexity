"""Finite checks of jump capacity, changes of scalar argument, and layer ranges."""
from itertools import combinations
from math import isqrt


def check(w):
    subsets = sorted(range(1 << w), key=int.bit_count, reverse=True)
    pairs = [(1 << i) | (1 << j) for i, j in combinations(range(w), 2)]
    q = len(pairs)
    all_edges = (1 << q) - 1
    induced = {a: sum(1 << i for i, b in enumerate(pairs) if a & b == b)
               for a in subsets}
    opt = [next(a.bit_count() for a in subsets if not induced[a] & g)
           for g in range(all_edges + 1)]

    # Brute-force matchings, largest first, stored as (edges, vertices).
    choices = []
    for size in range(w//2, 0, -1):
        for ix in combinations(range(q), size):
            vertices = 0
            for i in ix:
                vertices |= pairs[i]
            if vertices.bit_count() == 2*size:
                choices.append((sum(1 << i for i in ix), vertices))
    blocks = jumps = 0
    for g in range(1, all_edges + 1):
        cover = w - opt[g]
        matching, _ = next((e, a) for e, a in choices if e & g == e)
        max_jump = min(isqrt(w-1)+1, matching.bit_count())
        if max_jump == 1 and cover != 1:
            assert g.bit_count() == 3 and g in induced.values()
            max_jump = 2
        assert max_jump**2 >= cover
        blocks += 1
        for t in range(1, max_jump+1):
            if t > matching.bit_count():
                assert t == 2
                edges, vertices = g, next(a for a in subsets if induced[a] == g)
            else:
                edges, vertices = next((e, a) for e, a in choices
                                       if e.bit_count() == t and e & matching == e)
            for j in range(max(2*t, 2), w+1):
                inside = next(a for a in subsets
                              if a.bit_count() == j and a & vertices == vertices)
                before = all_edges ^ induced[inside]
                after = before | edges
                assert (before ^ after) & ~g == 0
                assert (opt[before], opt[after]) == (j, j-t)
                jumps += 1

    groups = [[] for _ in range(q+1)]
    for g, a in enumerate(opt):
        groups[g.bit_count()].append(a)
    for s in range(w//2, q+1):
        assert min(groups[s]) <= w-w//2
        a = next(i for i in range(2, w+1) if i*(i-1)//2 >= s)
        assert max(groups[s]) >= w-a
    return blocks, jumps, q+1-w//2


if __name__ == "__main__":
    values = [check(w) for w in range(2, 7)]
    print("blocks, jumps and fixed counts", tuple(map(sum, zip(*values))))
