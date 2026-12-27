"""Finite structural checks for switch.md and walks.md. Run with Python 3."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import comb
from random import Random


def subsets(xs, limit=None):
    xs = tuple(xs)
    for i in range(1 + (len(xs) if limit is None else min(limit, len(xs)))):
        for x in combinations(xs, i):
            yield frozenset(x)


def graph_checks(stats):
    # Each edge has two distinct dart IDs even for a loop.
    for size in (2, 3):
        verts = set(range(size))
        pairs = list(combinations_with_replacement(verts, 2))
        for m in range(2, 5):
            for edges in combinations_with_replacement(pairs, m):
                ends = [x for e in edges for x in e]
                if any(ends.count(x) < 2 for x in verts):
                    continue
                stats["graphs"] += 1
                darts = range(2*m)
                full = frozenset(range(m))

                def vertices(es):
                    return {x for i in es for x in edges[i]}

                for removed in subsets(full):
                    left, live = full - removed, set(verts)
                    while True:
                        deg = Counter(x for i in left for x in edges[i])
                        small = {x for x in live if deg[x] < 2}
                        if not small:
                            break
                        live -= small
                        left = frozenset(i for i in left if set(edges[i]) <= live)
                    assert len(left) - len(live) >= m - size - len(removed)
                    assert sum(ends.count(x) - deg[x] for x in live) <= 2*len(removed)
                    stats["peelings"] += 1

                paths = [(i,) for i in darts]
                for length in range(1, 4):
                    groups = defaultdict(list)
                    for path in paths:
                        s, t = ends[path[0]], ends[path[-1] ^ 1]
                        ids = frozenset(i // 2 for i in path)
                        groups[s, t].append(ids)
                        for old in subsets(full):
                            if ids <= old:
                                continue
                            new = vertices(ids) - (vertices(old) | {s, t})
                            assert len(ids - old) >= len(new) + 1
                            stats["fresh_walks"] += 1
                    for family in groups.values():
                        # Reuse of an edge set still counts as distinct walks.
                        for x, y, z in combinations(family, 3):
                            union = x | y | z
                            assert len(union) > len(vertices(union))
                            stats["triples"] += 1
                    if length < 3:
                        paths = [path + (j,) for path in paths for j in darts
                                 if ends[path[-1] ^ 1] == ends[j] and path[-1] ^ 1 != j]


def check_dag(n, gates, h, stats):
    # Positions 0,...,n-1 are raw. Gate predecessors are a tuple with
    # repetitions, possibly empty. Every tap in the ORIGINAL DAG is tested.
    inputs = set(range(n))
    pred = [()] * n + gates
    nodes = range(len(pred))
    cones = []
    for v, pins in enumerate(pred):
        cones.append({v}.union(*(cones[p] for p in pins)))
    inside, terminals = set(), []
    for v in nodes:
        if len(cones[v] - inside) >= h:
            inside.update(cones[v])
            terminals.append(v)
    out = defaultdict(list)
    for v in sorted(inside):
        for p in pred[v]:
            out[p].append(v)
    for i, v in enumerate(terminals):
        out[v].append(len(pred) + i)
    sinks = set(range(len(pred), len(pred) + len(terminals)))
    count = {}
    for v in sorted(inside):
        assert out[v]
        if len(out[v]) == 1:
            count[v] = 1 + sum(count[p] for p in pred[v])
            if count[v] >= h:
                out[v].append(len(pred) + len(sinks))
                sinks.add(out[v][-1])
                stats["extra_terminals"] += 1
        if len(out[v]) >= 2:
            count[v] = 0
    assert len(sinks)*h <= 2*len(pred)

    expanded = []
    for v in nodes:
        frontier, todo = set(), [v]
        while todo:
            w = todo.pop()
            if w in inside or w in inputs:
                frontier.add(w)
            else:
                todo.extend(pred[w])
        assert len(frontier) <= 3*h + 1
        expanded.append(frontier)

    forks = {v for v in inside if len(out[v]) >= 2}

    def stretch(v):
        seq = [v]
        while v not in forks | sinks:
            v, = out[v]
            seq.append(v)
        return seq

    initial = {i: stretch(i) for i in sorted(inputs & inside)}
    groups = defaultdict(list)
    for i, p in initial.items():
        groups[p[-1]].append(i)
    own = {v: group[0] for v, group in groups.items()}
    owners = forks.intersection(own)
    records, blocked, nxt = {}, {}, {}
    arrivals = Counter(p[-1] for p in initial.values())
    for v in sorted(forks):
        paths = [stretch(w) for w in out[v]]
        arrivals.update(p[-1] for p in paths)
        if v not in owners or len(paths) != 2:
            continue
        nxt[v] = {p[-1] for p in paths}
        records[v] = {own[w] for w in ({v} | nxt[v].intersection(owners))}
        blocked[v] = {x for i in records[v] for x in initial[i]}
        blocked[v].update(x for p in paths for x in p[:-1])
    assert all(val <= 6*h+3 for val in arrivals.values())
    vcount = len(forks - owners) + len(sinks) + 1
    assert len(records)-vcount >= 3*len(own) - len(gates) - 4*len(sinks)-1

    def reached(free, cut):
        live = set(free) - cut
        for v in range(n, len(pred)):
            if v not in cut and live.intersection(pred[v]):
                live.add(v)
        return live

    for i in inputs - inside:
        for tap in reached([i], set()):
            assert i in expanded[tap]
            stats["outside"] += 1
    for v, members in groups.items():
        for i, j in combinations(members, 2):
            before = set(initial[i][:-1] + initial[j][:-1])
            for tap in reached([i, j], {v}):
                assert before & expanded[tap]
            stats["paired"] += 1

    for U in subsets(records, 5):
        if not U:
            continue
        successors = set.union(*(nxt[v] for v in U))
        Q, W = successors - owners, (successors & owners) - U
        free = set.union(*(records[v] for v in U))
        assert free == {own[v] for v in U | W}
        cut = Q | W
        avoiding = reached(free, cut)
        bad = set.union(*(blocked[v] for v in U))
        for tap in nodes:
            if not (bad & expanded[tap]):
                assert tap not in avoiding
                stats["unspoiled"] += 1
            elif tap in avoiding and tap not in inputs:
                stats["early_internal"] += 1
        stats["owners"] += 1
        stats["external_owner"] += bool(W)
        stats["nested"] += bool(U & successors)
        excess = len(U) - len(Q) - bool(successors & owners)
        assert len(free) - len(cut) >= excess
        stats["positive"] += excess > 0
    stats["dags"] += 1


def dag_checks(stats):
    rng = Random(572)
    for _ in range(500):
        n = rng.randrange(4, 12)
        gates = []
        for j in range(rng.randrange(n, 3*n)):
            v = j+n
            gates.append(tuple(rng.randrange(v) for _ in range(rng.choice((0, 1, 2, 2, 2, 2)))))
        for h in (2, 3, 6, 9):
            check_dag(n, gates, h, stats)
    # A single final terminal. Repeating each pin makes many parallel edges.
    gates = [(i, i) for i in range(8)] + [(8, 9)]
    gates.extend((16+j, 10+j) for j in range(6))
    check_dag(8, gates, 23, stats)
    for name in ("positive", "external_owner", "nested", "early_internal",
                 "outside", "paired", "extra_terminals", "unspoiled"):
        assert stats[name] > 0


def raw_and_tree(stats):
    # Two blocks of size four, one hit allowed in each.
    n, t, k = 8, 1, 2
    words = [x for x in product((0, 1), repeat=n)
             if sum(x[:4]) <= t and sum(x[4:]) <= t]
    for d in range(k, n):
        g = d // k
        groups = [tuple(range(i, min(n, i+g))) for i in range(0, n, g)]
        menus = [sum(sel, ()) for sel in combinations(groups, k)]
        assert max(map(len, menus)) <= d
        seen = set()
        for x in words:
            j = next(j for j, names in enumerate(menus)
                     if all(i in names for i, bit in enumerate(x) if bit))
            rec = j, tuple(x[i] for i in menus[j])
            assert rec not in seen
            seen.add(rec)
            stats["raw"] += 1
        for taps in combinations(range(n), d):
            count = len({tuple(x[i] for i in taps) for x in words})
            assert count <= sum(comb(d, j) for j in range(k+1))
            stats["raw_lists"] += 1
    seen, union = set(), set()
    for x in words:
        log, answer = [], [0]*n

        def visit(i, size):
            bit = int(any(x[i:i+size]))
            union.add((i, size))
            log.append(bit)
            if size == 1:
                answer[i] = bit
            elif bit:
                visit(i, size//2)
                visit(i+size//2, size//2)

        for start in (0, 4):
            visit(start, 4)
        assert x == tuple(answer) and tuple(log) not in seen
        seen.add(tuple(log))
        stats["adaptive"] += 1
    assert all((i, 1) in union for i in range(n))
    for taps in subsets(sorted(union)):
        unit_images = {tuple(i <= j < i+size for i, size in taps) for j in range(n+1)}
        assert len(unit_images) <= len(taps)+1
        if len(unit_images) == n+1:
            assert len(taps) >= n
        stats["tree_lists"] += 1


if __name__ == "__main__":
    totals = Counter()
    graph_checks(totals)
    dag_checks(totals)
    raw_and_tree(totals)
    print(dict(sorted(totals.items())))
