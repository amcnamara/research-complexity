"""Exact exhaustive check of the signed five-label ordering witnesses."""

from collections import Counter
from itertools import combinations, permutations


V = range(5)
PAIRS = tuple(combinations(V, 2))
TO_BIT = {pair: 1 << k for k, pair in enumerate(PAIRS)}
FULL = (1 << len(PAIRS)) - 1


def arrows(mask):
    return {(i, j) if mask & b else (j, i) for (i, j), b in TO_BIT.items()}


def mask_of(edges):
    return sum(TO_BIT.get(edge, 0) for edge in edges)


def relabel(edges, perm):
    return mask_of((perm[i], perm[j]) for i, j in edges)


def score_type(edges):
    wins = Counter(i for i, _ in edges)
    scores = ''.join(str(v) for v in sorted(wins[i] for i in V))
    if scores == '11233':
        mid, = [i for i in V if wins[i] == 2]
        k = sum((mid, j) in edges for j in V if wins[j] == 1)
        scores += f'/{k}'
    return scores


# Numerators with common denominator 24.
SIGNED = {'01234': 4, '01333': 12, '02233': -4, '11224': -3,
          '11233/1': 4, '22222': 2}


def violations():
    for i in V:
        yield 'star', [(i, j) for j in V if i != j]
    for i, j, k in combinations(V, 3):
        cycle = [(i, j), (j, k), (k, i)]
        yield 'cycle', cycle
        yield 'cycle', [(b, a) for a, b in cycle]


def faces(weights, event):
    """Yield one sum per consistent literal refinement, retaining duplicates across events."""
    fixed = mask_of(event) | mask_of((b, a) for a, b in event)
    free = FULL ^ fixed
    base = mask_of(event)
    # For each subset of additional fixed bits, bin all completions by those bits.
    extra = free
    while True:
        sums = Counter()
        assignment = free
        while True:
            sums[extra & assignment] += weights[base | assignment]
            if not assignment:
                break
            assignment = (assignment - 1) & free
        assert len(sums) == 1 << extra.bit_count()
        yield from sums.values()
        if not extra:
            break
        extra = (extra - 1) & free


def check(table, denominator, expected):
    weights = [table.get(score_type(arrows(x)), 0) for x in range(FULL + 1)]
    unseen = set(range(FULL + 1))
    rows = []
    while unseen:
        x = min(unseen)
        graph = arrows(x)
        orbit = {relabel(graph, p) for p in permutations(V)}
        assert orbit <= unseen and {weights[y] for y in orbit} == {weights[x]}
        unseen -= orbit
        rows.append((score_type(graph), len(orbit), weights[x], len(orbit) * weights[x]))
    assert len(rows) == 12
    print('score, orbit size, weight numerator, total numerator', sorted(rows))
    assert sum(weights) == expected * denominator
    print('total', sum(weights), '/', denominator)
    bounds = {}
    for name, event in violations():
        sums = list(faces(weights, event))
        assert len(sums) == 3 ** (len(PAIRS) - len(event))
        assert max(map(abs, sums)) <= denominator
        row = min(sums), max(sums), sum(s == denominator for s in sums)
        assert row == bounds.setdefault(name, row)
    print('per anchor (min, max, number at upper bound)', bounds)


if __name__ == '__main__':
    check(SIGNED, 24, 27)
