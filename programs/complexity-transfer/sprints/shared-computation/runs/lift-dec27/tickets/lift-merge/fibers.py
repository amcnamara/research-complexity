"""Check the two implication paths in scopes.md using only the standard library."""
from collections import Counter, defaultdict
from itertools import combinations, product


# Coordinates are (x,a,b,c,d). An entry gives the two variables and
# the unique local assignment falsifying the implication.
edges = [((0, 1), (1, 0)), ((1, 2), (1, 0)), ((2, 0), (1, 1)),
         ((0, 3), (0, 0)), ((3, 4), (1, 0)), ((4, 0), (1, 0))]


def project(row, i):
    return tuple(row[j] for j in edges[i][0])


def failed(word):
    return tuple(i for i, (_, pattern) in enumerate(edges) if project(word, i) == pattern)


def addresses(m):
    low, high = [], []
    for u, v, w in product(range(m), repeat=3):
        plus = (u+v) % m
        other = (u+w) % m
        low.append((u, v, plus, w, other))
        high.append((u, v, w, plus, other))
    return low, high


def inspect(rows, m, private):
    # Find every clause for which an endpoint outside each other
    # scope still varies on every fiber of that other clause.
    fibers = defaultdict(list)
    for row in rows:
        for i in range(len(edges)):
            fibers[i, project(row, i)].append(row)
    assert len(fibers) == 6*m*m
    assert {len(values) for values in fibers.values()} == {len(rows)//(m*m)}
    designated = []
    for i, (scope, _) in enumerate(edges):
        if all(any(len({row[k] for row in values}) > 1
                   for k in set(scope) - set(edges[j][0]))
               for (j, _), values in fibers.items() if i != j):
            designated.append(i)

    # Independently check row and column exclusion against the maximal
    # sink for each designated pattern. Match the hand proof's private
    # words, fixing off-address bits on the tested clause only.
    for (j, pattern), values in fibers.items():
        for i in designated:
            for goal in product(range(m), repeat=2):
                if j == i and pattern == goal:
                    continue
                for row in values:
                    if project(row, i) == goal:
                        continue
                    table = {(k, x): private[j][k] for k, x in enumerate(row)}
                    for k in edges[j][0]:
                        for x in range(m):
                            if x != row[k]:
                                table[k, x] = 1-private[j][k]
                    # Missing cells are free, and can be chosen to disagree.
                    if any(table.get((k, x)) != bit
                           for k, x, bit in zip(edges[i][0], goal, edges[i][1])):
                        break
                else:
                    raise AssertionError((j, pattern, i, goal))
    return designated


def check_tree(m, rows):
    # Replay every row and full Bob table. Group leaves by the actual
    # transcript of address, trigger bit, local address and clause.
    groups = defaultdict(lambda: [set(), set()])
    for row in rows:
        for bits in range(1 << (5*m)):
            word = tuple((bits >> (j*m+x)) & 1 for j, x in enumerate(row))
            side = 0 if word[0] else 3
            i = next(j for j in range(side, side+3) if project(word, j) == edges[j][1])
            assert i in failed(word)
            r, c = groups[row[0], word[0], row[1 if word[0] else 3], i]
            r.add(row)
            c.add(bits)
    assert len(groups) == 6*m*m
    for (*_, i), (r, c) in groups.items():
        scopes = {project(row, i) for row in r}
        addresses_used, = scopes
        idx, required = edges[i]
        for bits in c:
            assert tuple((bits >> (j*m+x)) & 1 for j, x in zip(idx, addresses_used)) == required
    return 2*len(groups)-1


if __name__ == "__main__":
    words = list(product(range(2), repeat=5))
    assert all(failed(z) for z in words)
    private = {i: next(z for z in words if failed(z) == (i,)) for i in range(6)}
    for m in (2, 3, 4, 5):
        low, high = addresses(m)
        assert len(set(low)) == len(set(high)) == m**3
        assert {(x,a,c,b,d) for x,a,b,c,d in low} == set(high)
        expected = Counter({pair: m for pair in product(range(m), repeat=2)})
        for i, j in combinations(range(5), 2):
            for rows in (low, high):
                assert Counter((r[i], r[j]) for r in rows) == expected
        assert inspect(low, m, private) == []
        assert inspect(high, m, private) == [1, 4]
        if m <= 3:
            assert inspect(list(product(range(m), repeat=5)), m, private) == list(range(6))
        if m == 2:
            assert check_tree(m, low) == 47
        print(m, "addresses,", m**3, "rows, low =", 12*m*m-1,
              "high >=", 13*m*m-1, "full >=", 15*m*m-1)
