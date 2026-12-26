"""Integral greedy expansion.  Uses the previously published chain insertion."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
import sys

PIN = "9318f471a171c8acfdc23f81676d5007264b76a6"
PARENT = "programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal-degree/"
with TemporaryDirectory() as tmp:
    for name in ("chains.py", "forest.py", "transfer.py"):
        (Path(tmp)/name).write_bytes(check_output(["git", "show", PIN+":"+PARENT+name]))
    sys.path.insert(0, tmp)
    import chains as ch
    import transfer as tr
    import forest as fo
    sys.path.pop(0)


def scan(w, anchor):
    """Generate integer records, exposing anchors on queried edges only."""
    edges = sorted(w, key=ch.pair)

    def run(start, active, lit, sign):
        for j in range(start, len(edges)):
            a = edges[j]
            if active.intersection(a):
                lit = lit | {a}
                continue
            if a not in anchor:
                yield from run(j+1, active.union(a), lit | {a}, sign)
                return
            yield from run(j+1, active.union(a), lit | {a[::-1]}, -sign)
            # The other branch uses the constant 1 and leaves the rows as is.
        yield sign, active, lit

    yield from run(0, ch.EMPTY, ch.EMPTY, 1)


@cache
def projection(v, cover, lit, new=None):
    return ch.project(v, cover, ch.EMPTY, lit, new)


def expand(v, w, anchor, cover=None):
    out, events, work = Counter(), 0, 0
    if cover is not None:
        assert all(set(a) & cover for a in w) and ch.cycle(w)
        assert not projection(v, cover, w)
    for sign, d, lit in scan(w, anchor):
        events += 1
        assert all(set(a) & d for a in lit)
        if cover is None:
            ch.inc(out, projection(v, d, lit), sign)
            continue
        assert len(d | cover) <= 2*len(cover)
        for c, z in ((cover, sign), (d, -sign)):
            for a in sorted((d | cover)-c):
                extra = projection(v, c, lit, a)
                assert all(tr.one_cycle(e) and len(e) <= len(v) for e in extra)
                ch.inc(out, extra, z)
                work += sum(map(abs, extra.values()))
                c = c | {a}
    assert all(type(x) is int for x in out.values())
    return ch.clean(out), events, work


def ungrouped(v, w, anchor):
    # Independent expansion into the literal basis opposite to the anchor.
    fixed = w - anchor
    optional = sorted(w & anchor)
    out = Counter()
    for t in range(len(optional)+1):
        for chosen in combinations(optional, t):
            m = fixed | {a[::-1] for a in chosen}
            ch.inc(out, projection(v, ch.greedy(m), m), (-1)**t)
    return ch.clean(out)


def check(n):
    v = tuple(range(n))
    cube = list(ch.orientations(v))
    patterns = {frozenset(c) for x in cube for t in range(len(x)+1)
                for c in combinations(x, t)}
    stats = Counter()
    for w in patterns:
        cover = next(frozenset(c) for k in range(n) for c in combinations(v, k)
                     if all(set(e).intersection(c) for e in w))
        count = 0
        for a in cube:
            f, events, _ = expand(v, w, a)
            count += events
            assert f == ungrouped(v, w, a)
            if len(cover) <= 1:
                assert ch.reduce_poly(f) == ch.reduce_poly({w: 1})
                stats["row"] += 1
            if ch.cycle(w):
                g, branches, cost = expand(v, w, a, cover)
                assert events == branches and cost >= sum(map(abs, g.values()))
                assert ch.reduce_poly(f) == ch.reduce_poly(g)
                stats["triangle"] += 1
            stats["pattern"] += 1
        assert count <= 2**len(cover)*len(cube)
    print("labels", n, "all anchors and patterns", dict(stats))


def adverse():
    v = tuple(range(7))
    cover = frozenset({0, 1})
    both = ch.star(0, v[2:]) | ch.star(1, v[2:])
    w = (both-{(0, 2)}) | {(0, 1), (1, 2), (2, 0)}
    for e in (w, (w-{(0, 3)}) | {(3, 0)}):
        stats = Counter()
        for t in range(len(e)+1):
            for a in combinations(e, t):
                stats[sum(1 for _ in scan(e, frozenset(a)))] += 1
        mean = Fraction(sum(j*wgt for j, wgt in stats.items()), sum(stats.values()))
        assert mean <= 4
        g, k, _ = expand(v, e, e, cover)
        assert k == max(stats)
        assert ch.reduce_poly(g) == ch.reduce_poly(ungrouped(v, e, e))
        print("two rows", len(e), "max records", k, "mean", mean,
              "agreeing anchor", tr.frequencies(g))
    # Three vertex-disjoint stars, four leaves each.
    w = frozenset((5*i, 5*i+j) for i in range(3) for j in range(1, 5))
    counts = [sum(1 for _ in scan(w, frozenset(a)))
              for k in range(len(w)+1) for a in combinations(w, k)]
    assert max(counts) == 5**3
    mean = Fraction(sum(counts), len(counts))
    assert mean == (2-Fraction(1, 16))**3
    print("three disjoint rows", max(counts), "mean", mean)


if __name__ == "__main__":
    check(3)
    check(4)
    adverse()
