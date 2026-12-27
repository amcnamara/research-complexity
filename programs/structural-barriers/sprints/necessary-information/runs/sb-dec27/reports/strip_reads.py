"""Finite controls for strip_reads.md. Standard library only."""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product


def geometry(radius):
    labels = range(-radius, radius + 1)
    triples = [
        ((1, x), (2, y), (3, -x - y))
        for x, y in product(labels, repeat=2)
        if -x - y in labels
    ]
    assert len(triples) == 3 * radius * (radius + 1) + 1
    pairs = [pair for t in triples for pair in combinations(t, 2)]
    assert len(pairs) == len(set(pairs))
    return triples


def finite_trace():
    # Three successful requests in a linear triple family. Allow any subset
    # of the other requests to be unsuccessful by testing each three-set.
    triples = geometry(1)
    windows = range(3)
    probes = list(combinations_with_replacement(windows, 2))
    subsets = [set(s) for i in range(4) for s in combinations(windows, i)]
    count = 0
    for selected in combinations(triples, 3):
        names = set().union(*selected)
        for trace in product(probes, repeat=3):
            cover = {n: set() for n in names}
            matching = {n: 0 for n in names}
            for triple, edge in zip(selected, trace):
                for n in triple:
                    if cover[n].isdisjoint(edge):
                        matching[n] += 1
                        cover[n].update(edge)
            exposed = {n: 0 for n in names}
            for subset in subsets:
                seen = set()
                for triple, edge in zip(selected, trace):
                    if subset.issuperset(edge):
                        seen.update(triple)
                for n in seen:
                    exposed[n] += 1
            for n in names:
                assert F(exposed[n], 8) >= 1 - F(3, 4) ** matching[n]
                assert len(cover[n]) <= 2 * matching[n]
            listed = {i: {n for n in names if i in cover[n]} for i in windows}
            heavy = {i for i in windows if len(listed[i]) >= 3}
            light_pairs = set()
            batches = [{0}, {1, 2}]
            assigned = [[], []]
            for triple, edge in zip(selected, trace):
                if not heavy.isdisjoint(edge):
                    other = edge[1] if edge[0] in heavy else edge[0]
                    assigned[int(other != 0)].append(triple)
                    continue
                i = next(i for i in edge if len(listed[i].intersection(triple)) >= 2)
                pair = tuple(sorted(listed[i].intersection(triple))[:2])
                assert (i, pair) not in light_pairs
                light_pairs.add((i, pair))
            for batch, group in zip(batches, assigned):
                seen = set()
                for triple, edge in zip(selected, trace):
                    if (batch | heavy).issuperset(edge):
                        seen.update(triple)
                assert all(seen.issuperset(t) for t in group)
                assert len(group) <= len(seen) ** 2
            assert len(light_pairs) + sum(map(len, assigned)) == 3
            count += 1
    return count


if __name__ == "__main__":
    for radius in range(32):
        geometry(radius)
    print("Trace checks:", finite_trace())
    p, t = F("0.05822"), F("0.40017")
    c = 3 * p**2 / 4
    full = 1 - t * (1 - 3 * p + 3 * p**2 - c)
    reduced = full - t * c
    assert reduced < F(2, 3) < full
    print("Vertical coverage with triples:", full, float(full))
    print("Without triples:", reduced, float(reduced))
