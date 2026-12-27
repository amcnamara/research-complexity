"""Supervisor alignment, unmodified WIDTH graph with deleted logical connections.
From repository root use python3 -B. Structural identities only.
"""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from runpy import run_path
from subprocess import check_output

pin = "76e034c471ab67166c79a23d82874e61a1443002"
base = Path("programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets")
for f in ("lift-width/checks.py", "lift-regular/route.py", "lift-regular/grid.py"):
    assert (base / f).read_bytes() == check_output(["git", "show", pin + ":" + str(base / f)])
regular = run_path(str(base / "lift-regular/route.py"))


def component(edges, n, dead):
    adj = [set() for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        if i not in dead:
            adj[u].add(v)
            adj[v].add(u)
    todo = set(range(n))
    pieces = []
    while todo:
        stack = [todo.pop()]
        part = set(stack)
        while stack:
            for z in adj[stack.pop()] & todo:
                stack.append(z)
                todo.remove(z)
                part.add(z)
        pieces.append(part)
    return max(pieces, key=len)


def test(k, m):
    edges = regular["WIDTH"]["cubic"](k)
    n = 8*k*k
    stars, owners, adj, wires, tuples, _, _ = regular["build"](edges, m)
    # Sacrifice both halves of source edge 0 and the extra charge tree.
    groups = defaultdict(lambda: defaultdict(list))
    for i, (u, v, (e, j), _) in enumerate(wires):
        if not 1 <= e < len(edges):
            continue
        for a, b in ((u, v), (v, u)):
            groups[e, j][a].append(b)
    assert len(groups) == (len(edges)-1)*m
    centers = set(tuples.values())
    seen = set()
    counts = Counter()
    for (e, j), g in groups.items():
        u, v = edges[e]
        ends = {a for a, ns in g.items() if len(ns) == 1}
        assert ends == set(g) & centers
        assert (seen & set(g)) <= ends
        seen.update(g)
        expected = {a for (w, data), a in tuples.items()
                    if w in (u, v) and data[stars[w].index(e)] == j}
        assert ends == expected and len(ends) == 2*m*m
        # One bit per physical site. Trace from every possible first hit to
        # every legal selected center, including those on the near side.
        for goal in ends:
            reached = set()
            work = [(goal, -1, 0)]
            while work:
                z, prev, syndrome = work.pop()
                assert z not in reached
                reached.add(z)
                assert syndrome ^ (1 << z) == 1 << goal
                counts["hit"] += 1
                counts["coincident"] += z == goal
                if z in ends and owners[z] != owners[goal]:
                    counts["channel"] += 1
                for other in g[z]:
                    if other != prev:
                        work.append((other, z, syndrome ^ (1 << z) ^ (1 << other)))
            assert reached == set(g)
    # Test bridge pivots outside the asymptotic budget as adverse controls.
    if k <= 2:
        for number in range(3):
            for damaged in combinations(range(1, len(edges)), number):
                dead = {0, *damaged}
                prior = component(edges, n, dead)
                for i, (u, v) in enumerate(edges):
                    if i in dead or u not in prior:
                        continue
                    assert v in prior
                    after = component(edges, n, dead | {i})
                    if 2 * len(after) > n:
                        assert after <= prior and after.intersection((u, v))
                        counts["pivots"] += 1
                        counts["bridge"] += after != prior
                    else:
                        counts["no_giant"] += 1
    print(k, m, dict(counts))
    return counts


if __name__ == "__main__":
    assert __debug__
    totals = sum((test(k, m) for k, m in ((1, 2), (2, 2), (3, 2), (2, 3))), Counter())
    assert totals["bridge"] > 0 and totals["coincident"] > 0
    print("total", dict(totals))
