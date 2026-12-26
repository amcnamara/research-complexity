"""Finite structural checks of slots.md. No isomorphism subroutine is tested."""
from collections import defaultdict
from itertools import combinations, product
from random import Random


def pair(i, j):
    assert i != j
    return (min(i, j), max(i, j))


def minterms():
    v, b = 5, 4
    pairs = list(combinations(range(v), 2))
    group = [list(range(i*b, i*b+b)) for i in range(len(pairs))]
    mins = set()
    for clique in combinations(range(v), 3):
        blocks = [group[pairs.index(e)] for e in combinations(clique, 2)]
        for parts in product(*(combinations(q, 3) for q in blocks)):
            mins.add(sum(1 << i for block in parts for i in block))
    count = 0
    for i, j in combinations(range(b*len(pairs)), 2):
        mask = (1 << i) | (1 << j)
        stable = all((s ^ mask) in mins for s in mins
                     if (s & mask).bit_count() == 1)
        assert stable == (i//b == j//b)
        count += 1
    hits = 0
    for v in range(5, 8):
        for star in combinations(combinations(range(v), 2), v-1):
            if all(set(a) & set(b) for a, b in combinations(star, 2)):
                assert set.intersection(*(set(a) for a in star))
                hits += 1
    return len(mins), count, hits


def records():
    # Tiny thresholded HC with five vertices. The formula uses the
    # disjunction of the ten triangles for this finite fixture only.
    parts = [[{i: 0}, {i: 1}] for i in range(40)]
    def fold(args, gate):
        wire = args[0]
        for j in args[1:]:
            out = len(parts)
            parts.append([{wire: u, j: w, out: gate(u, w)}
                          for u, w in product(range(2), repeat=2)])
            wire = out
        return wire
    old = {}
    for e, block in zip(combinations(range(5), 2), range(0, 40, 4)):
        old[e] = fold([fold(c, min) for c in combinations(range(block, block+4), 3)], max)
    triangles = [fold([old[e] for e in combinations(c, 2)], min)
                 for c in combinations(range(5), 3)]
    out = fold(triangles, max)
    parts[out] = [rec for rec in parts[out] if rec[out]]
    uses = defaultdict(lambda: [[], []])
    conflict = set()
    n = 0
    for part in parts:
        conflict.update(combinations(range(n, n+len(part)), 2))
        for record in part:
            for w, val in record.items():
                for r in uses[w][1-val]:
                    conflict.add((r, n))
                uses[w][val].append(n)
            n += 1
    return n, conflict, [2*i+1 for i in range(40)]


def checks():
    n, fixed, sites = records()
    records_set = set(range(n))
    anchors = list(range(n, n+40))
    reserve = [(n+40+3*i, n+41+3*i, n+42+3*i) for i in range(4)]
    for one, zero, _ in reserve:
        fixed.add(pair(one, zero))
    core = set(range(n+60))
    all_low = fixed | {pair(s, a) for s, a in zip(sites, anchors)}
    all_low |= {pair(x, a) for x, _, a in reserve}
    comp = [0]*len(core)
    for x, y in all_low:
        comp[x] += 1
        comp[y] += 1
    rnd = Random(33901)
    branches = recovered = accidental = 0
    for word in range(1024):
        low = set()
        for i in range(10):
            low.update(rnd.sample(range(4*i, 4*i+4), 2-((word >> i) & 1)))
        missing = fixed | {pair(sites[i], anchors[i]) for i in low}
        missing |= {pair(x, a) for x, _, a in reserve}
        erased = {pair(s, a) for i, (s, a) in enumerate(zip(sites, anchors))
                  if i % 4 < 2}
        erased |= {pair(x, a) for x, _, a in reserve[:2]}
        # A false anchor candidate at a high nondesignated site.
        spare = n+59
        for i in range(40):
            if i % 4 >= 2 and i not in low:
                erased.add(pair(sites[i], spare))
                break
        used = {i for e in erased for i in e}
        unused = sorted(core-used)
        rnd.shuffle(unused)
        for a, b in zip(unused[:60:2], unused[1:60:2]):
            if pair(a, b) not in all_low:
                erased.add(pair(a, b))
        mate = {x: y for a, b in erased for x, y in [(a, b), (b, a)]}
        graph = [set() for _ in core]
        for x, y in missing-erased:
            graph[x].add(y)
            graph[y].add(x)
        live = core.copy()
        while True:
            nxt = {x for x in live if len(graph[x] & live) >= 2}
            if live == nxt:
                break
            live = nxt
        assert live == records_set
        marks = {x for x in live if comp[x] == 1+len(graph[x] & live)}
        assert marks == set(sites)
        dropped = {x for x in core-live if not (graph[x] & live) and comp[x] == 2}
        assert dropped == {x for x, _, _ in reserve}
        isolated = {x for x in core if not graph[x]}
        slot = {}
        for x in marks:
            if graph[x]-live:
                slot[x] = next(iter(graph[x]-live))
            elif mate.get(x) in isolated:
                slot[x] = mate[x]
                isolated.remove(mate[x])
        for x in marks-slot.keys():
            slot[x] = isolated.pop()
        assert len(set(slot.values())) == len(sites)
        optional = {pair(s, slot[s]) for s in sites}
        assert all(x in dropped or y in dropped or e in optional or
                   (x in live and y in live)
                   for e in missing for x, y in [e])
        assert {i for i, s in enumerate(sites) if pair(s, slot[s]) in missing} == low
        accidental += sum(slot[s] != anchors[i] for i, s in enumerate(sites))
        recovered += sum(pair(s, slot[s]) in erased for s in sites)
        branches += 1
    return branches, recovered, accidental


if __name__ == "__main__":
    print("minterms, swaps, stars", minterms())
    print("layouts, erased pairs used, new anchor choices", checks())
