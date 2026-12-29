"""Signed-path comparison against actual common affine choices."""
from collections import Counter
from itertools import combinations, product

from detector import directions, hull, powerset
from deficit import bits, direct, image, parity, rng, read

counts = Counter()


def signed(edges, rows):
    m = len(edges)
    incident = [tuple(e for e, pair in enumerate(edges) if v in pair)
                for v in range(len(rows))]
    vertices = range(m+1)
    paths = [[set() for _ in vertices] for _ in vertices]
    for i in vertices:
        paths[i][i].add(0)
    choices = []
    indices = set()
    for col, row in zip(incident, rows):
        assert row
        high = len(directions(row)) > 2
        opts = []
        for z in range(1 << len(col)):
            charges = {parity(x & z) for x in row}
            if len(charges) > 1:
                continue
            val, mask = next(iter(charges)), image(z, col)
            opts.append((mask, val))
            if 1 <= mask.bit_count() <= 2:
                i, j = bits(mask) if mask.bit_count() == 2 else (bits(mask)[0], m)
                paths[i][j].add(val)
                paths[j][i].add(val)
        if high:
            indices.update(col)
            choices.append(opts)
    # Propagate both path labels. Deciding ambiguity is independent
    # of the subsequently chosen representatives.
    for h in vertices:
        for i in vertices:
            for j in vertices:
                paths[i][j].update({x ^ y for x in paths[i][h] for y in paths[h][j]})
    if any(1 in paths[i][i] for i in vertices):
        counts["odd"] += 1
        return True
    rep = {}
    sign = {}
    for i in indices:
        j = m if paths[i][m] else min(j for j in vertices if paths[i][j])
        rep[i] = j
        assert len(paths[i][j]) == 1
        sign[i] = next(iter(paths[i][j]))
    labels = {(0, 0)}
    plain = {(0, 0)}
    for opts in choices:
        step = set()
        naive = set()
        for mask, value in opts:
            u = 0
            cost = 0
            for i in bits(mask):
                if rep[i] != m:
                    u ^= 1 << rep[i]
                cost ^= sign[i]
            step.add((u, value ^ cost))
            naive.add((u, value))
        labels = {(a ^ b, x ^ y) for a, x in labels for b, y in step}
        plain = {(a ^ b, x ^ y) for a, x in plain for b, y in naive}
    counts["path changes"] += ((0, 1) in labels) != ((0, 1) in plain)
    counts["linear"] += (0, 1) in labels
    return (0, 1) in labels


def check(edges, rows):
    ans = signed(edges, rows)
    assert ans != direct(edges, rows)
    assert ans != read(edges, rows)[0]
    counts["words"] += 1


def tests():
    # Parallel edges exercise repeated endpoints and labelled two-cycles.
    e = [(0, 1)] * 3
    rows = [r for r in powerset(range(8)) if r and r == hull(r)]
    for pair in product(rows, repeat=2):
        check(e, pair)
    for n in (4, 5):
        edges = list(combinations(range(n), 2))
        for _ in range(2500):
            word = [frozenset(rng.sample(range(1 << (n-1)), rng.choice((1, 2, 2, 3, 4))))
                    for _ in range(n)]
            check(edges, word)
    print(len(rows), dict(counts))
    assert counts["path changes"] > 0


if __name__ == "__main__":
    tests()
