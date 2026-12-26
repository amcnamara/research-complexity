"""Finite checks for hall.md and mixing.md. Python 3 standard library."""
from itertools import combinations, permutations
from random import Random


def hall(n):
    cases = tight = 0
    perms = [sum(1 << (n*i + c) for i, c in enumerate(p)) for p in permutations(range(n))]
    subsets = [s for size in range(1, n+1) for s in combinations(range(n), size)]
    for mask in range(1 << (n*n)):
        if any(mask & p == p for p in perms):
            continue
        nb = [{c for c in range(n) if mask >> (n*i+c) & 1} for i in range(n)]
        if not all(nb) or max(map(len, nb)) > 3 or any(sum(c in z for z in nb) > 3
                                                      for c in range(n)):
            continue
        s = next(s for s in subsets if len(set.union(*(nb[i] for i in s))) < len(s))
        reach = {s[0]}
        for _ in s:
            reach |= {i for i in s if any(nb[i] & nb[j] for j in reach)}
        assert reach == set(s)
        rhs = n + len(s) - 2
        assert mask.bit_count() >= rhs
        tight += mask.bit_count() == rhs
        cases += 1
    print("side", n, "negative graphs with nonempty rows", cases, "tight", tight)


def enough(graph, k):
    """Direct truth table check of the native clique predicate on tiny graphs."""
    def check(vertices, target):
        while vertices.bit_count() >= target:
            if target <= 1:
                return True
            i = vertices.bit_length() - 1
            vertices ^= 1 << i
            if vertices & graph[i] == vertices:
                target -= 1
                continue
            if check(vertices & graph[i], target-1):
                return True
        return False
    return check((1 << len(graph))-1, k)


def graph(v, yes, no, data, embed=None):
    # Optional growing host replaced by K2,2 with diagonal flags 4 and 7.
    x, y, q, z, a, u, w, d = data
    k = (v+1)//2
    b = v-k+1
    B = 2*b+k
    n = 14*v
    used = 0
    g = [0] * n

    def reserve(count):
        nonlocal used
        used += count
        return list(range(used-count, used))

    def edge(i, j, high=True):
        assert i != j and g[i] >> j & 1 == 0
        if high:
            g[i] |= 1 << j
            g[j] |= 1 << i

    def join(left, right):
        for i in left:
            for j in right:
                edge(i, j)

    def complete(block):
        for i, j in combinations(block, 2):
            edge(i, j)

    old, aux = reserve(v), reserve(2*b)
    left, right = reserve(v+1), reserve(v+1)
    tmp, selectors = reserve(B-3), reserve(3)
    center, leaves = reserve(1)[0], reserve(4)
    active = list(range(used))
    fillers = reserve(7*v-B-3)
    assert used <= n
    for i, j in combinations(old, 2):
        pos = (i, j)
        val = ((pos in yes and pos in no) or (pos in yes-no and x) or (pos in no-yes and y))
        if embed is not None:
            val = pos in embed
        edge(i, j, val)
        edge(left[i], right[j], val)
    edge(left[-1], right[-1], embed is None and not no-yes and y)
    join(old, aux)
    for i in range(2*b-1):
        val = (q, a, d)[i] if i < 3 else True
        edge(aux[-1], aux[i], val)
        for j in range(1, b):
            edge(aux[(i+j) % (2*b-1)], aux[(i-j) % (2*b-1)], val)
    complete(tmp)
    join(tmp, left+right)
    for t, val in enumerate((z, u, w)):
        for j in tmp:
            edge(selectors[t], j, not t or j != tmp[0] or q)
        if embed is None:
            i, j = min(yes-no) if t else min(no-yes, default=(v, v))
            edge(selectors[t], left[i], val)
            edge(selectors[t], right[j], val)
    join(old+aux+left+right+tmp+selectors, [center]+leaves)
    edge(leaves[0], leaves[3])
    edge(leaves[1], leaves[2])
    for l, flag in zip(leaves, (a, u, w, d)):
        edge(center, l, flag)
    join(active, fillers)
    complete(fillers)
    return g


def test_embedding():
    rand = Random(70)
    total = nested = overshoot = 0
    for v in (4, 5, 6, 7):
        k = (v+1)//2
        edges = set(combinations(range(v), 2))
        for case in range(10):
            yes = set(combinations(range(k), 2))
            yes |= {e for e in sorted(edges) if case == 0 or rand.random() < .4}
            # A (k-1)-partite no graph, sometimes nested.
            no = {e for e in sorted(edges) if (e[0]-e[1]) % (k-1) and rand.random() < .7}
            if case % 2:
                no &= yes
            nested += no <= yes
            overshoot += yes == edges
            for mask in range(256):
                data = tuple(mask >> i & 1 for i in range(8))
                x, y, q, z, a, u, w, d = data
                truth = ((x and q) or (y and z)) and ((a and d) or (u and w))
                g = graph(v, yes, no, data)
                assert enough(g, 7*v) == truth
                total += 1
            for side, active in ((yes, (1, 0)), (no, (0, int(bool(no-yes))))):
                fixed = (*active, 1, 0, 1, 0, 0, 1)
                assert graph(v, yes, no, fixed) == graph(v, yes, no, fixed, embed=side)
    print("native assignments", total, "nested pairs", nested, "complete yes graphs", overshoot)


if __name__ == "__main__":
    for size in range(2, 5):
        hall(size)
    test_embedding()
