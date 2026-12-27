"""Small deterministic rank and cycle checks for the graph criterion. Python 3.12+."""

from collections import Counter, deque
from itertools import combinations, product
from sys import argv

from networks import rank


def times(a, b):
    """Binary coefficients modulo z^2+z+1."""
    w = (b if a & 1 else 0) ^ (b << 1 if a & 2 else 0)
    return w ^ 7 if w & 4 else w


def step(w, length, a):
    out = w
    for i in range(length - 1):
        x, y = w >> (4 * i) & 3, w >> (4 * i + 2) & 3
        z = times(a, x) ^ y
        out ^= (z | times(a, z) << 2) << (4 * i + 4)
    return out


def orbit(length):
    # Low digit pair (1,0), with an identical copy on each side.
    idx = {1: 0}
    queue = deque(idx)
    graph = []
    while queue:
        w = queue.popleft()
        row = []
        for a in range(4):
            t = step(w, length, a)
            assert t & 15 == 1 and step(t, length, a) == w
            if t not in idx:
                idx[t] = len(idx)
                queue.append(t)
            row.append(idx[t])
        assert len(set(row)) == 4
        graph.append(row)
    return graph


def girth(graph):
    """Test for an even cycle through a vertex, in a bipartite double cover.

    Each breadth-first level has a prescribed parity. Repetition on such a
    level witnesses two shortest paths, hence a cycle no longer than twice
    the depth. Every shortest cycle is witnessed from one of its vertices.
    """
    best = 2 * len(graph) + 2
    for start in range(len(graph)):
        seen = [{start}, set()]
        layer = {start}
        depth = 0
        while layer and 2 * (depth + 1) < best:
            depth += 1
            side = depth % 2
            later = set()
            for v in layer:
                for w in graph[v]:
                    if w in seen[side]:
                        continue
                    if w in later:
                        best = 2 * depth
                        break
                    later.add(w)
                if best == 2 * depth:
                    break
            seen[side].update(later)
            layer = later
    assert best <= 2 * len(graph)
    return best


def growth(large):
    for length in range(2, 8 if large else 7):
        graph = orbit(length)
        n = len(graph)
        b = n - rank(sum(1 << j for j in row) for row in graph)
        g = girth(graph)
        assert length < g <= 2 << (length - 1).bit_length()
        print("length, side, girth, gap, gap*g/m", length, n, g, b, round(b*g/(4*n), 6))


def incidence():
    pairs = list(combinations(range(6), 2))
    lines = [s for s in combinations(range(15), 3)
             if len(set().union(*(pairs[i] for i in s))) == 6]
    assert len(lines) == 15
    a = [sum(1 << i for i in line) for line in lines]
    b = [sum(1 << j for j, row in enumerate(a) if row >> i & 1) for i in range(15)]

    def words(matrix):
        return [x for x in range(1 << 15)
                if all((x & row).bit_count() % 2 == 0 for row in matrix)]

    def cycles(x, y):
        adj = {}
        for j, line in enumerate(lines):
            if x >> j & 1:
                for i in line:
                    if y >> i & 1:
                        adj.setdefault(j + 15, set()).add(i)
                        adj.setdefault(i, set()).add(j + 15)
        assert all(len(nb) == 2 for nb in adj.values())
        count = size = 0
        while adj:
            here = next(iter(adj))
            todo = [here]
            count += 1
            component = 0
            while todo:
                u = todo.pop()
                if u in adj:
                    component += 1
                    todo.extend(adj.pop(u))
            assert component >= 8
            size += component
        return count, size

    left, right = words(b), words(a)
    assert len(left) == len(right) == 32
    totals = Counter(cycles(x, y) for x, y in product(left, right))
    print("circuits, length -> count", sorted(totals.items()))
    sampled = sum(totals.values())
    assert sum(num * t for (num, _), t in totals.items()) == 1032 < 5 * sampled // 4
    assert sum(size * t for (_, size), t in totals.items()) == 45 * sampled // 4


if __name__ == "__main__":
    incidence()
    growth("--large" in argv)
