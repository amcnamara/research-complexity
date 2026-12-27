"""Finite checks for proof.md. Python 3.12+, standard library only."""

from collections import Counter
from itertools import combinations, pairwise, permutations, product

from rail import paths3


def edges(g):
    return [(i, j) for i, row in enumerate(g) for j in sorted(row) if i < j]


def edge(u, v):
    return min(u, v), max(u, v)


def graph(n, pairs):
    g = [set() for _ in range(n)]
    for u, v in pairs:
        assert u != v and v not in g[u]
        g[u].add(v)
        g[v].add(u)
    assert all(len(row) <= 3 for row in g)
    return g


def ball(g, i):
    return {i} | g[i] | {j for k in g[i] for j in g[k]}


def comp_max(g):
    seen = set()
    best = 0
    for x in range(len(g)):
        if x in seen:
            continue
        todo = [x]
        seen.add(x)
        for u in todo:
            for v in g[u] - seen:
                todo.append(v)
                seen.add(v)
        best = max(best, len(todo))
    return best


def cycles(g):
    def visit(path):
        x, u = path[0], path[-1]
        if x in g[u] and len(path) >= 3 and path[1] < u:
            yield path
        if len(path) < 5:
            for v in g[u]:
                if x < v and v not in path:
                    yield from visit(path + (v,))

    return sorted((c for x in range(len(g)) for c in visit((x,))),
                  key=lambda c: (len(c), c))


def darts(c):
    return list(pairwise(c + c[:1]))


def inverse(word):
    return tuple((v, u) for u, v in reversed(word))


def cancels(word):
    stack = []
    for a, b in word:
        if stack and stack[-1] == (b, a):
            stack.pop()
        else:
            stack.append((a, b))
    return not stack


def project(g, family, tally):
    # Select cycles. Record directed substitutes before contracting.
    used = set()
    selected = {}
    for c in family:
        if paths3(c) & used:
            tally["omitted"] += 1
            continue
        used.update(paths3(c))
        selected[c] = darts(c)
    steps = []
    while selected:
        mult = Counter(edge(u, v) for ds in selected.values() for u, v in ds)
        drop = []
        for c, ds in selected.items():
            exposed = [j for j, e in enumerate(ds) if mult[edge(*e)] == 1]
            if exposed:
                j = exposed[0]
                a, b = ds[j]
                steps.append(((a, b), inverse(ds[j+1:] + ds[:j])))
                drop.append(c)
        if not drop:
            break
        for c in drop:
            del selected[c]
    # Residual blocks, including singletons.
    block = list(range(len(g)))
    for ds in selected.values():
        for a, b in ds:
            x, y = block[a], block[b]
            if x != y:
                block = [x if z == y else z for z in block]
    tally["nontrivial residuals"] += bool(selected)
    tally["deletions"] += len(steps)
    route = {(a, b): (((a, b),) if block[a] != block[b] else ())
             for a in range(len(g)) for b in g[a]}
    for (a, b), ds in reversed(steps):
        word = tuple(p for e in ds for p in route[e])
        route[a, b], route[b, a] = word, inverse(word)
    for (a, b), word in route.items():
        cur = block[a]
        for u, v in word:
            assert cur == block[u] and cur != block[v]
            cur = block[v]
        assert cur == block[b] and route[b, a] == inverse(word)
    for c in family:
        assert cancels(p for e in darts(c) for p in route[e])
    return route


def check(g, tally):
    cs = cycles(g)
    route = project(g, cs, tally)
    n = len(g)
    # Start with three copies. Re-pair each base edge by a permutation of
    # sheets, and restore every deleted edge by composing along its route.
    def shift(i, word):
        return (i + sum(1 if a < b else -1 for a, b in word)) % 3

    def permute(i, word):
        for a, b in word:
            # Two noncommuting transpositions, both self-inverse.
            fixed = (a + b) % 2
            if i != fixed:
                i = 3 - fixed - i
        return i

    for transport in (shift, permute):
        lift = graph(3*n, ((a + n*i, b + n*transport(i, route[a, b]))
                           for a, b in edges(g) for i in range(3)))
        tally[transport.__name__ + " larger"] += comp_max(lift) > comp_max(g)
        for x in range(3*n):
            src = ball(lift, x)
            dst = ball(g, x % n)
            assert len(src) == len(dst) and {u % n for u in src} == dst
            for u in src:
                # Projection preserves labels, true degree and the entire
                # induced adjacency, even at the two-step boundary.
                assert len(lift[u]) == len(g[u % n])
                assert {v % n for v in lift[u] & src} == g[u % n] & dst
        tally["balls"] += 3*n
    tally["cycles"] += len(cs)
    tally["graphs"] += 1
    return cs


def all_small():
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            subset = [p for j, p in enumerate(pairs) if mask >> j & 1]
            if max(Counter(u for e in subset for u in e).values(), default=0) <= 3:
                yield graph(n, subset)


def strip(k):
    # Across each group of three steps, the other rail swaps the interiors.
    n = 3*k + 1
    other = [0]
    for i in range(0, n - 1, 3):
        other.extend([i+2, i+1, i+3])
    return graph(2*n, list(pairwise(range(n))) + list(pairwise(n+i for i in other))
                 + [(i, n+i) for i in range(n)])


def inflate(source, twists):
    m = len(source)
    pairs = []
    for u, nb in enumerate(source):
        assert len(nb) == 3
        pairs.extend((u, m+3*u+j) for j in range(3))
    for i, (u, v) in enumerate(edges(source)):
        a = 4*m + 2*i
        pairs.append((a, a+1))
        for x, y, bit in [(u, v, 0), (v, u, twists >> i & 1)]:
            corners = [m+3*x+j for j, z in enumerate(sorted(source[x])) if z != y]
            pairs.extend([(a, corners[bit]), (a+1, corners[1-bit])])
    return graph(7*m, pairs)


def cubic_ball(g, i):
    # Enumerate every rooted automorphism of the depth-two cubic tree.
    # Record all 15 possible undirected edges across its leaf set.
    assert len(g[i]) == 3 and len(ball(g, i)) == 10
    best = 1 << 15
    for first in permutations(g[i]):
        branches = [tuple(g[x] - {i}) for x in first]
        for flips in product(range(2), repeat=3):
            order = [b[t ^ flip] for b, flip in zip(branches, flips) for t in range(2)]
            idx = {v: j for j, v in enumerate(order)}
            # Encode each pair at its upper triangle index.
            bits = sum(1 << (j*(11-j)//2 + idx[v]-j-1)
                       for j, u in enumerate(order) for v in g[u]
                       if v in idx and idx[v] > j)
            best = min(best, bits)
    return best


def main():
    small = Counter()
    for g in all_small():
        check(g, small)
    assert small["graphs"] == 12911
    print("Labelled subcubic graphs, orders 1 through 6:", dict(small))

    mixed = Counter()
    for k in (1, 2, 5, 20, 80):
        g = strip(k)
        cs = check(g, mixed)
        mult = Counter(edge(*e) for c in cs for e in darts(c))
        assert set(map(len, cs)) == {4, 5}
        assert all(mult[e] >= 2 for e in edges(g))
    print("Crossed strips:", dict(mixed))

    pent = Counter()
    k4 = graph(4, combinations(range(4), 2))
    k33 = graph(6, product(range(3), range(3, 6)))
    cube = graph(8, ((x, x ^ bit) for x in range(8) for bit in (1, 2, 4) if x & bit))
    types = {2: set(), 3: set()}
    for source in (k4, k33, cube):
        m = len(source)
        masks = range(1 << len(edges(source))) if m <= 6 else (0, 1, 17, 2345, 4095)
        for mask in masks:
            g = inflate(source, mask)
            cs = check(g, pent)
            assert len(cs) == 3*m and all(len(c) == 5 for c in cs)
            assert {edge(*e) for c in cs for e in darts(c)} == set(edges(g))
            for i in range(len(g)):
                b = cubic_ball(g, i)
                r = 3 if i < m else 2
                assert b.bit_count() == r
                types[r].add(b)
    assert len(types[2]) == len(types[3]) == 1
    print("Pentagon constructions:", dict(pent), "boundary masks:", types)


if __name__ == "__main__":
    main()
