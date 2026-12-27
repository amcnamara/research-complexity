"""Compare total and component guards on fixed four-regular graphs."""

from itertools import combinations, product
from paths import check, equation, fields, inspect


def blocks():
    # Replace each vertex of K5 with a four-clique. Order each cycle first.
    pairs = [(4 * w + i, 4 * w + (i + 1) % 4) for w in range(5) for i in range(4)]
    pairs += [(4 * w + i, 4 * w + i + 2) for w in range(5) for i in (0, 1)]
    for a, b in combinations(range(5), 2):
        pairs.append((4 * a + b - 1, 4 * b + a))
    assert len(set(map(frozenset, pairs))) == 40
    inc = [[e for e, pair in enumerate(pairs) if w in pair] for w in range(20)]
    assert all(len(row) == 4 for row in inc)
    return [(u, inc[u].index(e), v, inc[v].index(e)) for e, (u, v) in enumerate(pairs)]


def price(edges, rows, prune):
    labels = [set(j for group in inspect(row)[1] for j in group) for row in rows]
    if prune:
        while True:
            new = [s.copy() for s in labels]
            for u, i, v, j in edges:
                for a, x, b, y in [(u, i, v, j), (v, j, u, i)]:
                    if not any(code >> (1 + y) & 1 for code in labels[b]):
                        new[a] -= {code for code in labels[a] if code >> (1 + x) & 1}
            if new == labels:
                break
            labels = new
    counts = [[sum(code >> (i + 1) & 1 for code in group) for i in range(4)]
              for group in labels]
    costs = [(max(1, *row) - 1).bit_length() for row in counts]
    reach = [{w} for w in range(len(rows))]
    for u, i, v, j in edges:
        if counts[u][i] and counts[v][j]:
            reach[u].add(v)
            reach[v].add(u)
    for middle in range(len(rows)):
        for group in reach:
            if middle in group:
                group.update(reach[middle])
    return sum(costs), max(sum(costs[w] for w in group) for group in reach)


def fixture(edges, edited, fixed_slot):
    masks = fields(edges, range(20))
    raw = [equation(s, int(w == 0)) for w, s in enumerate(masks)]
    rows = raw[:]
    for w in edited:
        rows[w] &= equation(1 << fixed_slot, 0)
    assert all(row.bit_count() == (4 if w in edited else 8) for w, row in enumerate(rows))
    return rows


if __name__ == "__main__":
    es = blocks()
    count = 0
    for locations in product(range(4), repeat=5):
        edited = {4 * i + offset for i, offset in enumerate(locations)}
        rows = fixture(es, edited, 0)
        assert price(es, rows, False) == price(es, rows, True) == (5, 1)
        count += 1
    assert check(es, rows, set(range(4)), range(len(es))) == (5, 2)
    # A unilateral label on a diagonal admits a first action which cannot
    # ultimately be matched. No true history gets into the next clique.
    unilateral = fixture(es, {0, 4, 8, 12, 16}, 2)
    assert price(es, unilateral, False) == (5, 1)
    assert price(es, unilateral, True) == (0, 0)
    assert check(es, unilateral, set(range(4)), range(len(es))) == (5, 2)
    u, i, w, j = es[20]
    assert inspect(unilateral[u])[1][i] and not inspect(unilateral[w])[1][j]
    crossing = fixture(es, {0}, 3)
    assert price(es, crossing, False) == (1, 1)
    assert price(es, crossing, True) == (0, 0)
    assert check(es, crossing, set(range(4)), range(len(es))) == (1, 2)
    concentrated = fixture(es, {0, 1, 2, 3}, 0)
    assert price(es, concentrated, True) == (4, 4)
    print("placements, minimum total deletions, maximum component cost", count, 20, 1)
    print("unilateral cost after pruning, concentrated cost", 0, 4)
