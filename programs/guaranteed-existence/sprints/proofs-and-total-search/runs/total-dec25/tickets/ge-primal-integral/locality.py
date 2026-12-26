"""Exact controls for reading small sets of active triangle labels."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb
from anchor import ch, fo, tr
from runpy import run_path
from subprocess import check_output
from tempfile import TemporaryDirectory
from pathlib import Path

PIN = "dcdc4ca1fafe2fe039e70e810c5df4e4d4a64441"
ROOT = "programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/"
with TemporaryDirectory() as tmp:
    source = Path(tmp)/"coherent.py"
    source.write_bytes(check_output(["git", "show", PIN+":"+ROOT+"ge-primal-intervals/coherent.py"]))
    old = run_path(str(source))
old["pattern"].__globals__["appendix"] = old["pinned"](old["BASE"], "ge-primal/verify.py")["appendix"]


def triangles(v):
    for a, b, c in combinations(v, 3):
        e = frozenset({(a, b), (b, c), (c, a)})
        yield e
        yield frozenset(t[::-1] for t in e)


def head(v, x):
    reach = {i: {i} | {b for a, b in x if a == i} for i in v}
    for k in v:
        for i in v:
            if k in reach[i]:
                reach[i].update(reach[k])
    return {i for i in v if len(reach[i]) == len(v)}


def check(n):
    v = tuple(range(n))
    ts = tuple(triangles(v))
    q = fo.deficit(v)
    assert all(tr.one_cycle(e) for e in q)
    cost = Counter()
    for e, c in q.items():
        t, = (t for t in ts if t <= e)
        cost[t] += abs(c)
    points = {}
    guards = {}
    for t in ts:
        active = {a for a, _ in t}
        tail = tuple(sorted(set(v)-active))
        y = t | ch.orient(tail) | frozenset((i, j) for i in active for j in tail)
        assert [u for u in ts if u <= y] == [t] and head(v, y) == active
        points[t] = y
        guards[t] = t | ch.star(max(active), tail)
    tables = {k: old["listing"](v, k) for k in range(3, n)}
    if n > 3:
        assert tables[3] == Counter(guards.values())
    for k, table in tables.items():
        assert sum(map(abs, table.values())) <= 3**k*comb(n, k)
        assert all(tr.one_cycle(e) and len(e) == n for e in table)
    bad = Counter()
    for x in ch.orientations(v):
        h = head(v, x)
        f = int(len(h) > 1)
        hits = [t for t in ts if t <= x]
        if f:
            assert h <= {a for t in hits for a, _ in t}
        if len(hits) == 1:
            assert (guards[hits[0]] <= x) == bool(f)
        for k, table in tables.items():
            if sum(c for e, c in table.items() if e <= x) != f:
                assert len(h) > k
                bad[k] += 1
    # Evaluate both lifts on bare sources, guards, test lists and Q.
    # A refinement can only remove points in both of these positive tests.
    tests = set(ts) | set(guards.values()) | set(q)
    for table in tables.values():
        tests.update(table)
    local, shared = [], []
    for e in tests:
        ids = [t for t in ts if e <= points[t]]
        assert len(ids) <= 1
        local.append(sum(cost[t] for t in ids))
        shared.append(Fraction(len(ids)*sum(cost.values()), len(ts)))
    assert max(local) == max(cost.values())
    assert max(shared) == Fraction(sum(cost.values()), len(ts))
    print(n, "terms tested", len(tests), "mass", sum(cost.values()), "common",
          str(max(shared)), "same triangle", max(local), "outside failures", dict(bad))


if __name__ == "__main__":
    for n in range(3, 7):
        check(n)
