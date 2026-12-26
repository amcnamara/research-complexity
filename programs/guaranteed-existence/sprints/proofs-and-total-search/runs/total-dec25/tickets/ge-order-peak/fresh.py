"""Small controls for the optional alternating-path variant of averaging."""

from collections import Counter
from itertools import combinations

from queries import subsets


def edge(i, j):
    return min(i, j), max(i, j)


def minimum(vertices, edges, mandatory=()):
    for trial in subsets(sorted(vertices)):
        if trial.issuperset(mandatory) and all(not trial.isdisjoint(e) for e in edges):
            return trial
    raise AssertionError("not coverable on these vertices")


def scan(keys, positives):
    vs = range(len(keys))
    edges = sorted(combinations(vs, 2), key=lambda e: (tuple(sorted(keys[i] for i in e)), e))
    seen, ends = set(), set()
    for e in edges:
        if ends.isdisjoint(e):
            seen.add(e)
            if e in positives:
                ends.update(e)

    partner = {}  # collected vertex -> end
    walks = []
    while True:
        z = ends | partner.keys()
        seen.update(e for e in edges if z.issuperset(e))
        # For each reachable end, track a path that can free it.
        paths = {x: () for x in sorted(ends-set(partner.values()))}
        queue = list(paths)
        for x in queue:
            for y, other in partner.items():
                if other not in paths and edge(x, y) in positives:
                    assert edge(x, y) in seen
                    paths[other] = paths[x]+((x, y),)
                    queue.append(other)
        for e in edges:
            if e in seen or paths.keys().isdisjoint(e):
                continue
            seen.add(e)
            if e in positives:
                x, = paths.keys() & set(e)
                y = sum(e)-x
                assert y not in z
                for a, b in paths[x]:
                    partner[b] = a
                partner[y] = x
                assert len(partner) == len(set(partner.values()))
                walks.append(len(paths[x]))
                break
        else:
            break

    heavy = ends - paths.keys()
    leaves = {y for y, x in partner.items() if x in heavy}
    assert len(leaves) == len(heavy)
    known = positives & seen
    unread = set(edges) - seen
    assert all(not heavy.isdisjoint(e) for e in unread)
    assert all(not heavy.isdisjoint(e) for e in known if not leaves.isdisjoint(e))
    chosen = minimum(z, known, heavy)
    assert all(not chosen.isdisjoint(e) for e in known | unread)
    return seen, z, chosen, tuple(walks)


def graphs():
    stats = Counter()
    vs = tuple(range(6))
    edges = list(combinations(vs, 2))
    for f in subsets(edges):
        seen, z, chosen, walks = scan(vs, f)
        assert len(minimum(vs, f)) == len(chosen)
        assert len(z) <= 4*len(chosen)
        assert (seen, z, chosen, walks) == scan(vs, f & seen)
        stats['graphs'] += 1
        stats['reassigned'] += int(any(walks))
        stats['unread'] += int(len(seen) < len(edges))
    assert stats['reassigned'] and stats['unread']
    print("minimum cover", dict(stats))


def mixed():
    # Replace the two extra labels separately and jointly. The internal
    # replies, chosen rows and failed queries on either extra label must
    # be independent of the other extra label.
    inside = tuple(range(1, 9, 2))
    pool = tuple(range(0, 10, 2))
    i, j = 4, 5
    count = 0
    for f in subsets(list(combinations(range(4), 2))):
        old, z, chosen, walks = scan(inside, f)
        for a in pool:
            xa = scan(inside+(a,), f)[0]
            for b in pool:
                xb = scan(inside+(b,), f)[0]
                seen, group, rows, trace = scan(inside+(a, b), f)
                assert (group, rows, trace) == (z, chosen, walks)
                assert {e for e in seen if i not in e and j not in e} == old
                assert {x for x in range(4) if (x, i) in seen} == {
                    x for x in range(4) if (x, i) in xa}
                assert {x for x in range(4) if (x, j) in seen} == {
                    x for x in range(4) if (x, i) in xb}
                count += 1
    print("mixed draws", count)


if __name__ == '__main__':
    graphs()
    mixed()
