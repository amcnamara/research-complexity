"""Finite type, distinctness, cloning, growth and clock controls. No special libraries."""

from collections import defaultdict
from itertools import combinations, permutations
from math import perm


def read(graph, roots):
    # Each test returns its set of witnesses, with a closed bit repeated at all points.
    vertices = set(range(len(graph)))
    tests = [[] for _ in graph]
    for r in roots:
        p = graph[r]  # sees root
        q = {x for x in vertices if graph[x] - {r}}  # has nonroot neighbor
        outside = [p - graph[x] - {x} for x in vertices]  # nonedge to another point seeing root
        good = {x for x in q if not outside[x]}
        a = [(graph[x] & good) | ({x} & p) for x in vertices]
        for x in vertices:
            tests[x].extend((graph[x] & {r}, graph[x] - {r}, outside[x], a[x],
                             {r} if a[r] else set()))
    kinds = [(tuple(x == r for r in roots), tuple(map(bool, ws)))
             for x, ws in enumerate(tests)]
    return kinds, tests


def rebuild(graph, roots):
    kinds, tests = read(graph, roots)
    by_type = defaultdict(list)
    for x, ty in enumerate(kinds):
        by_type[ty].append(x)
    kings = {vs[0] for vs in by_type.values() if len(vs) == 1}
    assert set(roots) <= kings
    court = kings | {min(w) for x in kings for w in tests[x] if w}
    orig = sorted(court)
    slot = {}
    u = len(tests[0])
    for ty, vs in by_type.items():
        if len(vs) > 1:
            for j in range(3):
                for h in range(u):
                    slot[ty, j, h] = len(orig)
                    orig.append(vs[0])
    assert len(orig) <= (1 + 4*u) * len(by_type)
    copies = {x: j for (_, j, _), x in slot.items()}
    new = [set() for _ in orig]
    edge = {}

    def put(x, y, yes):
        key = min(x, y), max(x, y)
        assert x != y and key not in edge
        edge[key] = yes
        if yes:
            new[x].add(y)
            new[y].add(x)

    for x, y in combinations(range(len(orig)), 2):
        if y < len(court) or orig[x] in kings or orig[y] in kings:
            put(x, y, orig[y] in graph[orig[x]])
    for x, v in enumerate(orig):
        if v in kings:
            continue
        for h, witnesses in enumerate(tests[v]):
            if witnesses:
                w = min(witnesses)
                if w != v and w not in kings:
                    target = (copies.get(x, -1) + 1) % 3
                    put(x, slot[kinds[w], target, h], w in graph[v])
    for x, y in combinations(range(len(orig)), 2):
        if (x, y) not in edge:
            v, w = orig[x], orig[y]
            if w == v:
                w = next(i for i in by_type[kinds[v]] if i != v)
            put(x, y, w in graph[v])
    new_roots = [orig.index(r) for r in roots]
    assert read(new, new_roots)[0] == [kinds[v] for v in orig]
    if copies:
        x = next(iter(copies))
        new.append(new[x].copy())
        other = next(i for i in by_type[kinds[orig[x]]] if i != orig[x])
        if other in graph[orig[x]]:
            new[-1].add(x)
        for w in new[-1]:
            new[w].add(len(new) - 1)
        assert read(new, new_roots)[0] == [kinds[v] for v in orig + [orig[x]]]
    return len(orig), bool(copies)


def small():
    total = passed = cloned = 0
    for n in range(1, 6):
        pairs = list(combinations(range(n), 2))
        for mask in range(2 ** len(pairs)):
            graph = [set() for _ in range(n)]
            for j, (x, y) in enumerate(pairs):
                if mask >> j & 1:
                    graph[x].add(y)
                    graph[y].add(x)
            total += 1
            truth = [bool(read(graph, [x])[1][0][-1]) for x in range(n)]
            for k in (1, 2):
                wanted = [True]*k + [False]*k
                marked = [rs for rs in permutations(range(n), 2*k)
                          if [truth[r] for r in rs] == wanted]
                b = sum(truth)
                assert len(marked) == perm(b, k)*perm(n - b, k)
                if marked:
                    passed += 1
                    _, clone = rebuild(graph, marked[0])
                    cloned += clone
    print(total, "graphs,", passed, "signed instances rebuilt,", cloned, "with safe clone")

    # Large repeated classes with kings, including a distinct pair requiring an edge.
    clique = set(range(160))
    graph = [clique - {i} for i in range(160)] + [set() for _ in range(160)]
    roots = [0, 1, 160, 161]
    assert [bool(tests) for tests in read(graph, roots)[1][0][4::5]] == [1, 1, 0, 0]
    size, repeated = rebuild(graph, roots)
    assert repeated and size < len(graph)
    print("reduced", len(graph), "points to", size)
    isolates = lambda g: int(sum(not nbrs for nbrs in g) == 1)
    edge = [{1}, {0}, set()]
    assert isolates(edge) and not isolates(edge + [set()])


def timing():
    def logic_check(n, h):
        reached = 0
        for _ in range(h):
            reached = 2*reached + 1
            if reached >= n:
                return True
        return False

    for n in range(1, 4097):
        k = n.bit_length()
        assert not logic_check(n, k - 1) and logic_check(n, k)
    # Simulate every finite pattern of accepting source lengths through 10.
    overshoots = 0
    for mask in range(1 << 10):
        hits = [j for j in range(1, 11) if mask >> (j - 1) & 1]
        for j in range(1, 11):
            p = (j + 2)**2
            a = p.bit_length()
            n = 2 ** (8 + 2*a) - 1
            assert p <= 2**a - 1 and n < 2**10 * (p + 1)**2
            yes = any((h + 2)**2 < 2**a for h in hits)
            overshoots += yes and not any(h <= j for h in hits)
            work = 0
            answer = False
            if yes:
                for h in range(1, j + 1):
                    work += 1
                    if h in hits:
                        answer = True
                        break
            assert work <= min(hits, default=0)
            assert answer == any(h <= j for h in hits)
    print("4096 rank tests and 10240 bounded queries,", overshoots, "rounded false positives corrected")


if __name__ == "__main__":
    small()
    timing()
