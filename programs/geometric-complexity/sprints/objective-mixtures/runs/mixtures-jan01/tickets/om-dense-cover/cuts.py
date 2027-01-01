"""Finite controls for the independent choices of cuts, using integer masses."""

from itertools import combinations, permutations, product


def slacks():
    count = 0
    for x, y in product(range(1, 6), repeat=2):
        t = x + y
        for triple in combinations(range(t), 3):
            sides = [i < x for i in triple]
            if len(set(sides)) == 1:
                continue
            other = sides.index(sum(sides) == 1)
            u, v = (i for i in range(3) if i != other)
            pos = 0
            for column in product(range(2), repeat=t):
                row = [column[i] for i in triple]
                reading = sum((1 if sides[a] != sides[b] else -1)
                              for a, b in combinations(range(3), 2)
                              if row[a] == row[b])
                expected = row[u] == row[v] != row[other]
                assert 1 - reading == 2 * expected
                count += 1
                pos += expected
            assert 4 * pos == 2**t
    return count


def menus():
    # All 2+2 cuts on eight labels, omitting all four other labels.
    cuts = []
    coverage = {}
    for quartet in permutations(range(8), 4):
        i, j, k, l = quartet
        pair = tuple(sorted((tuple(sorted((i, j))), tuple(sorted((k, l))))))
        if pair not in cuts:
            cuts.append(pair)
        coverage[quartet] = pair
    hits = set()
    for (i, j, k, l), (a, b) in coverage.items():
        c, d = coverage[i, k, j, l]
        assert (a, b) != (c, d)
        assert all(len(set(x) & set(y)) == 1 for x in (a, b) for y in (c, d))
        hits.add(((a, b), (c, d)))
    return len(cuts), len(coverage), len(hits)


def fractional():
    # Four path positions with two nodes. Each mark is on the half-unit grid.
    laws = [v for v in product(range(3), repeat=2) if sum(v) <= 2]
    # A node's three bits indicate which path edges it separates.
    checks = 0
    for cuts in product(product((0, 1), repeat=3), repeat=2):
        if any(all(node) for node in cuts):
            continue
        for x in product(laws, repeat=4):
            score = sum(min(x[i][v], x[i + 1][v])
                        for v in range(2) for i in range(3) if cuts[v][i])
            assert score <= 4
            checks += 1
    return checks


if __name__ == "__main__":
    print("triangle slacks", slacks())
    print("cuts, orders, crossing pairs", *menus())
    print("fractional paths with no separating node", fractional())
