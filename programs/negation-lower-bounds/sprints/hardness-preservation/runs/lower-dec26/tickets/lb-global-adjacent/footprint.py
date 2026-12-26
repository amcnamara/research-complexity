"""Replay the local twist, branch symmetries and small-support exchange."""
from collections import defaultdict
from itertools import combinations, product
from random import Random


def add(g, u, v):
    assert u != v and v not in g[u]
    g[u].add(v)
    g[v].add(u)


def edge_set(g):
    return {(i, j) for i in g for j in g[i] if i < j}


def short(g, a, b, steps):
    seen = {a}
    for _ in range(steps):
        seen |= {v for u in seen for v in g[u] if (u, v) != (a, b)}
    return b in seen


def core(twist):
    g = defaultdict(set)
    even = [x for x in product(range(2), repeat=3) if sum(x) % 2 == 0]
    for v in range(4):
        for j, x in enumerate(even):
            for i in range(3):
                add(g, 10*v+j, 10*v+4+2*i+x[i])
    for u, v in combinations(range(4), 2):
        for s in range(2):
            add(g, 10*u+4+2*(v-1)+s, 10*v+4+2*u+(s ^ (twist == (u, v))))
    assert len(g) == 40 and all(len(x) == 3 for x in g.values())
    for u, v in edge_set(g):
        assert not short(g, u, v, 4)
        assert short(g, u, v, 5) == (u//10 == v//10)
        assert short(g, u, v, 12)
    return g


def placements():
    base = set(combinations(range(4), 2))
    twists = (set(), {(0, 1)})
    for k in (None, (0, 1)):
        core(k)
    # Changing the even vector in one gadget toggles a pair of links.
    options = []
    for v in range(4):
        incident = sorted(e for e in base if v in e)
        options.append([set(), *map(set, combinations(incident, 2))])
    states = set()
    for v in product(*options):
        err = twists[1].symmetric_difference(v[0])
        for s in v[1:]:
            err ^= s
        assert len(err) % 2 == 1
        if len(err) != 1:
            continue
        for mask in range(16):
            where = {i for i in range(4) if mask >> i & 1}
            if len(where) > 2 or where.intersection(*err):
                continue
            states.add(tuple(frozenset(v[i]) if i in where else None
                             for i in range(4)))
    checks = 0
    for s in states:
        for i in range(4):
            if s[i] is not None:
                assert s[:i]+(None,)+s[i+1:] in states
            elif s.count(None) > 2:
                assert any(s[:i]+(frozenset(x),)+s[i+1:] in states
                           for x in options[i])
            else:
                continue
            checks += 1
    return len(states), checks


def branch(m, active):
    g = defaultdict(set)
    for x in range(2, 2*m):
        add(g, x//2, x)
    for j in range(m):
        a = 2*m + 8*j
        add(g, m+j, a)
        for k in range(8):
            add(g, a+k, a+(k+1) % 8)
        if j in active:
            add(g, a+1, a+5)
    return g


def branch_checks():
    total = 0
    for m in (2, 4, 8, 16, 32):
        for low, high in [(set(), {0}), (set(range(1, m)), set(range(m)))]:
            g, h = branch(m, low), branch(m, high)
            for xor in range(m):
                def mapping(i):
                    if i >= 2*m:
                        j, k = divmod(i - 2*m, 8)
                        return 2*m + 8*(j ^ xor)+k
                    shift = m.bit_length()-i.bit_length()
                    return i ^ (xor >> shift)
                mapped = {tuple(sorted((mapping(u), mapping(v))))
                          for u, v in edge_set(g)}
                assert mapped < edge_set(h)
                assert len(edge_set(h) - mapped) == 1
                total += 1
    return total


def product_checks():
    total = 0
    for g in (branch(4, {0}), core(None)):
        for q in (2, 3, 4):
            graph = defaultdict(set)
            for i in g:
                for a, b in combinations(range(q), 2):
                    add(graph, (i, a), (i, b))
            for i, j in edge_set(g):
                for k in range(q):
                    add(graph, (i, k), (j, k))
            for a, b in edge_set(graph):
                if q == 2:
                    yes = sum(y in graph[x] for x in graph[a]-{b}
                              for y in graph[b]-{a}) >= 2
                else:
                    yes = bool(graph[a] & graph[b])
                assert yes == (a[0] == b[0])
                total += 1
    return total


def exchange():
    # An initial set of labels contains the inspected hub and all
    # neighbours of its lower preimage. Leave those stars in place.
    gen = Random(8827)
    n = 50
    g = defaultdict(set)
    for i in range(n):
        add(g, i, (i+1) % n)
        if i < n//2:
            add(g, i, i+n//2)
    fixed = {0, *g[0], 7, 8}
    free = set(range(n)) - fixed
    changes = 0
    for _ in range(500):
        path = gen.sample(range(1, n), n-1)
        seen = {tuple(sorted(e)) for e in zip(path, path[1:])}
        seen |= {(0, i) for i in range(1, n)}
        seen -= set(combinations(sorted(fixed), 2))
        assert not free.intersection(g[0])
        perm = list(range(n))

        def conflicts():
            return [(u, v) for u, v in edge_set(g)
                    if tuple(sorted([perm[u], perm[v]])) in seen]

        bad = conflicts()
        while bad:
            u = next(i for i in bad[0] if i in free)
            before = len(bad)
            for w in sorted(free - g[u] - {u}):
                if any(tuple(sorted((perm[t], perm[w]))) in seen for t in g[u]):
                    continue
                if any(tuple(sorted((perm[t], perm[u]))) in seen for t in g[w]):
                    continue
                perm[u], perm[w] = perm[w], perm[u]
                break
            bad = conflicts()
            assert len(bad) < before
            changes += 1
        assert all(perm[i] == i for i in fixed)
    return changes


if __name__ == "__main__":
    print("twist patterns and restrictions or extensions", placements())
    print("branch placements", branch_checks())
    print("product edges classified", product_checks())
    print("strict exchanges", exchange())
