"""Check exact greedy witnesses and the arbitrary-order price construction."""
from itertools import combinations, permutations
from math import inf
from random import Random


def edge(i, j):
    return min(i, j), max(i, j)


def scan(n, order, graph):
    blocks = [{i} for i in range(n)]
    forest, side = set(), {}
    for e in order:
        if e not in graph:
            continue
        a, b = (blocks[i] for i in e)
        if a is b:
            continue
        forest.add(e)
        side[e] = min((a, b), key=len)
        for v in (c := a | b):
            blocks[v] = c
    return forest, side, {frozenset(s) for s in blocks}


def odd_factor(n, tree):
    adj = [set() for _ in range(n)]
    for u, v in tree:
        adj[u].add(v)
        adj[v].add(u)
    todo = [i for i in range(n) if len(adj[i]) == 1]
    need = [True] * n
    factor = set()
    while todo:
        i = todo.pop()
        if not adj[i]:
            continue
        j = adj[i].pop()
        adj[j].remove(i)
        if need[i]:
            factor.add(edge(i, j))
            need[j] = not need[j]
            need[i] = False
        if len(adj[j]) == 1:
            todo.append(j)
    assert not any(need)
    assert factor <= tree
    assert all(sum(v in e for e in factor) % 2 for v in range(n))
    return factor


def exhaustive():
    n = 4
    edges = tuple(combinations(range(n), 2))
    graphs = [{e for i, e in enumerate(edges) if m >> i & 1}
              for m in range(1 << len(edges))]
    count = 0
    for order in permutations(edges):
        pos = {e: i for i, e in enumerate(order)}
        yes, no = [], []
        for g in graphs:
            f, sides, comps = scan(n, order, g)
            if all(len(c) % 2 == 0 for c in comps):
                yes.append((g, f, odd_factor(n, f)))
            else:
                prices = {e: {j for j in edges if pos[j] < pos[e]
                              and len(set(j) & sides[e]) == 1} for e in f}
                assert all(not (q & g) for q in prices.values())
                assert max(sum(j in q for q in prices.values()) for j in edges) <= 4
                no.append((g, f, prices))
        for y, fy, prices in no:
            for x, fx, p in yes:
                skipped = (fy & x) - fx
                assert all(prices[e] & (x - y) for e in skipped)
                assert 1 <= len(p - fy) <= len(fx - fy) <= len(x ^ y)
                assert len(fx - fy) <= len(x ^ y) + len(skipped)
                count += 1
    print("K4, all 720 orders, full yes/no pairs:", count)


def schedule(n, order):
    pos = {e: t for t, e in enumerate(order)}
    k = (n // 8).bit_length() - 1
    m = 1 << k
    vertices = set(range(n))
    seen = [set() for _ in range(n)]
    for stop, (a, b) in enumerate(order):
        seen[a].add(b)
        seen[b].add(a)
        if max(len(seen[a]), len(seen[b])) == m:
            w = a if len(seen[a]) == m else b
            break
    leaves = seen[w]
    pool = vertices - leaves - {w}
    y, splits = set(), []

    def visit(block, limit=inf):
        if len(block) == 1:
            return
        best = -1
        for i, j in combinations(sorted(block), 2):
            candidates = sorted((max(pos[edge(i, t)], pos[edge(j, t)]), t)
                                for t in pool - seen[i] - seen[j])
            assert len(candidates) >= n - 5 * m
            score = candidates[-3][0]
            if score > best:
                best, u, v = score, i, j
                chosen = candidates[-3:] if limit == inf else candidates[-3:-1]
        assert stop < best < limit
        for _, t in chosen:
            pool.remove(t)
            y.update([edge(u, t), edge(v, t)])
        left = {u} | set(sorted(block - {u, v})[:len(block)//2 - 1])
        right = block - left
        splits.append((order[best], left, right))
        visit(left, best)
        visit(right, best)

    visit(leaves)
    y.update(combinations(sorted(pool | {w}), 2))
    fy, sides, comps = scan(n, order, y)
    assert sorted(map(len, comps)) == [3*m-1, n-3*m+1]
    assert len(splits) == m - 1
    assert sum(len(left) for _, left, _ in splits) == k * m // 2
    pairs = set()
    for e, left, right in splits:
        assert e in fy and sides[e] & leaves in (left, right)
        for i in left:
            for j in right:
                assert edge(i, j) not in pairs
                pairs.add(edge(i, j))
                add = {edge(w, i), edge(w, j)}
                x = y | add
                fx, _, comps = scan(n, order, x)
                assert len(comps) == 1 and fy - fx == {e} and fx - fy == add
                odd_factor(n, fx)
    assert len(pairs) == m * (m-1) // 2
    return len(pairs)


if __name__ == "__main__":
    exhaustive()
    rng = Random(73)
    for n in (32, 46, 64, 128, 256):
        edges = list(combinations(range(n), 2))
        orders = [edges, edges[::-1], sorted(edges, key=lambda e: (e[1], e[0])),
                  sorted(edges, key=lambda e: (sum(e) % n, e[0]))]
        orders += [rng.sample(edges, len(edges)) for _ in range(4)]
        print(n, "vertices, 8 schedules, accepted extensions:",
              sum(schedule(n, order) for order in orders))
