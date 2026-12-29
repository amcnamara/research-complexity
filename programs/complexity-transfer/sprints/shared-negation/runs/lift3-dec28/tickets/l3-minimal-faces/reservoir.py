"""Check components.md and reservoir.md on finite graphs."""
from itertools import combinations, product


def subsets(n):
    return [tuple(i for i in range(n) if x >> i & 1) for x in range(1 << n)]


def component_test():
    # Hub and four physical vertices.
    vs = list(range(5))
    edges = list(combinations(vs, 2))
    cases = 0
    for es in subsets(len(edges)):
        adj = [[i == j for j in vs] for i in vs]
        for e in es:
            i, j = edges[e]
            adj[i][j] = adj[j][i] = True
        for k, i, j in product(vs, repeat=3):
            adj[i][j] |= adj[i][k] and adj[k][j]
        a = [any(row[:i]) for i, row in enumerate(adj)]
        count = sum(a)
        for b in range(1, len(vs)):
            rho = max(0, count - 4 + b + 1)
            classes = set(map(tuple, adj))
            assert bool(rho) == (len(classes) - 1 <= b)
            if rho == 0:
                continue
            n = rho + 4 - b - 1
            reps = [sum(a[:i] + a[i+1:]) >= n for i in vs]
            groups = [[adj[j][i] and reps[i] for j in vs] for i in vs]
            assert all(sum(col) == 1 for col in zip(*groups))
            for marks in subsets(5):
                yes = all(sum(g) % 2 == 0 or any(g[j] for j in marks) for g in groups[1:])
                feasible = [w for w in range(0, 32, 2)
                            if all(not w >> m & 1 for m in marks)
                            and all(not ((w >> edges[e][0]) ^ (w >> edges[e][1])) & 1 for e in es)]
                assert yes == all(w.bit_count() % 2 == 0 for w in feasible)
                cases += 1
    return cases


def defect_test():
    # A cubic prism with one edge removed at the attachment of the incoming bit.
    edges = [(i, (i + 1) % 5) for i in range(5)] + [
        (i + 5, (i + 1) % 5 + 5) for i in range(5)] + [(i, i+5) for i in range(1, 5)]
    masks = [sum(1 << i for i, e in enumerate(edges) if j in e) for j in range(10)]
    valid = {i: [] for i in range(10)}
    for w in range(1 << len(edges)):
        bad = [i for i in range(10) if ((w & masks[i]).bit_count() + int(i == 0)) % 2]
        assert bad  # incoming one is globally impossible
        if len(bad) == 1:
            valid[bad[0]].append(w)
    assert all(valid.values())
    domains = {}
    for p in range(5):
        for ss in combinations(range(10), p):
            seen = sum(1 << i for i, (u, v) in enumerate(edges) if u in ss or v in ss)
            todo = set(range(10))
            while todo:
                part = {todo.pop()}
                old = set()
                while part != old:
                    old = part.copy()
                    for i, (u, v) in enumerate(edges):
                        if not seen >> i & 1 and (u in part or v in part):
                            part.update((u, v))
                todo -= part
                if len(part) > 5:
                    assert part.isdisjoint(ss)
                    patterns = [{w & seen for w in valid[v]} for v in part]
                    assert all(x == patterns[0] for x in patterns)
                    domains[ss] = seen, patterns[0]
    count = 0
    for ss, (_, ps) in domains.items():
        for t in combinations(ss, len(ss) - 1) if ss else ():
            seen, old = domains[t]
            assert old == {w & seen for w in ps}
            count += 1
    return len(domains), count


def short_relations():
    # Forced path with nine vertices.
    rows = {w ^ (w << 1) for w in range(256)}
    assert rows == {x for x in range(512) if x.bit_count() % 2 == 0}
    assert [s for s in range(512) if all(not (s & r).bit_count() % 2
                                             for r in rows)] == [0, 511]
    return len(rows)


if __name__ == "__main__":
    print("component cases", component_test())
    print("defect domains and extension checks", defect_test())
    print("forced-path contributions", short_relations())
