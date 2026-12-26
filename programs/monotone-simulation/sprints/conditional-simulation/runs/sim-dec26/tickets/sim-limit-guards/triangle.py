"""Check explicit graphs and the prefix lengths in triangle.md."""
from itertools import combinations
from math import comb


def complete(group):
    return set(combinations(group, 2))


def triangular(edges, v):
    # Count the edges with a common neighbour, via vertex bit sets.
    neighbours = [0]*v
    for i, j in edges:
        assert 0 <= i < j < v
        neighbours[i] |= 1 << j
        neighbours[j] |= 1 << i
    return sum(bool(neighbours[i] & neighbours[j]) for i, j in edges)


def test(k):
    v = 2*k
    w, t = comb(v, 2)//2, k//2
    left, right = list(range(k)), list(range(k, v))

    yes = complete(left) | complete(right) | set(zip(left[:t], right[:t]))
    assert len(yes) == w and triangular(yes, v) == w-t

    close = complete(left) | complete(right[:-1]) | {(0, v-1)}
    for i, size in [(0, k-2), (1, t)]:
        close.update((i, j) for j in right[:size])
    assert len(close) == w and triangular(close, v) == w-1

    # The last two vertices are independent and see at most k-2 members
    # of either clique, and the two cliques have no cross edges.
    groups = [list(range(k-1)), list(range(k-1, v-2))]
    no = complete(groups[0]) | complete(groups[1])
    q, r = divmod(w-len(no), 4)
    for i in range(4):
        size = q + int(i < r)
        assert 2 <= size <= k-2
        no.update((a, v-2+i//2) for a in groups[i % 2][:size])
    assert len(no) == w and triangular(no, v) == w

    gap = k-t
    base = {(i, j) for i in left for j in right} - set(zip(left[:gap], right[:gap]))
    assert len(base) == w and triangular(base, v) == 0
    assert triangular(base | {(k-2, k-1)}, v) == 2*k+1
    for d in range(1, t+1):
        assert w-t+d <= w <= w-1+d
        assert 2*k+1 > d
    return t


if __name__ == "__main__":
    print("graph families", len(range(6, 129)))
    print("width checks", sum(test(k) for k in range(6, 129)))
