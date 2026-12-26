"""All the vertex orbits on the proposed first layer for 3 <= w <= 7."""

from collections import Counter
from itertools import combinations
from math import comb


def check(w):
    k = (w + 1) // 2
    e, target = comb(k, 2), comb(w, k)
    edges = list(combinations(range(w), 2))
    bit = {pair: 1 << i for i, pair in enumerate(edges)}
    cliques = {sum(bit[pair] for pair in combinations(vs, 2))
               for vs in combinations(range(w), k)}
    assert len(cliques) == target
    moves = []
    for i in range(w - 1):
        swap = list(range(w))
        swap[i:i + 2] = (i + 1, i)
        moves.append([bit[tuple(sorted((swap[u], swap[v])))] for u, v in edges])
    todo = {sum(1 << i for i in indices) for indices in combinations(range(len(edges)), e)}
    assert len(todo) == comb(len(edges), e)
    sizes = Counter()
    sums = {0}
    while todo:
        root = todo.pop()
        orbit = {root}
        queue = [root]
        while queue:
            mask = queue.pop()
            indices = []
            while mask:
                low = mask & -mask
                indices.append(low.bit_length() - 1)
                mask -= low
            for move in moves:
                other = sum(move[i] for i in indices)
                if other in todo:
                    todo.remove(other)
                    orbit.add(other)
                    queue.append(other)
                else:
                    assert other in orbit
        if root in cliques:
            assert orbit == cliques
            continue
        assert not (orbit & cliques)
        sizes[len(orbit)] += 1
        sums |= {s + len(orbit) for s in sums if s + len(orbit) <= target}
    assert target + sum(size * count for size, count in sizes.items()) == comb(len(edges), e)
    print(f"w={w} e={e} target={target} other_orbits={sizes.total()} "
          f"attainable_without_cliques={sorted(sums)}")
    return target not in sums


if __name__ == "__main__":
    for w in range(3, 8):
        assert check(w)
