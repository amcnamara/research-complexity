"""Width-optimal finite control. All axes and letters use zero-based indices."""
from itertools import combinations, product


def box(*strings):
    return tuple(frozenset(map(int, s)) for s in strings)


def contains(cell, point):
    return all(x in side for x, side in zip(point, cell, strict=True))


edges = tuple(box(*row.split()) for row in (
    '01 01 01 12', '23 01 12 01',
    '02 02 01 01', '13 02 02 02',
    '03 03 02 01', '12 03 01 02'))
fillers = tuple(box(*row.split()) for row in (
    '01 13 23', '01 23 13', '01 23 23', '01 03 03',
    '23 03 12', '23 12 03', '23 12 12', '23 03 13', '23 13 03',
    '12 03 12', '12 12 03'))
cells = edges + tuple((a,) + w for w in fillers for a in box('01', '23'))
assert len(cells) == 28 and max(len(s) for c in cells for s in c) == 2
sites = list(map(lambda s: tuple(map(int, s)), ('001', '002', '010', '020', '111', '200', '300')))
tests = [{i for i, c in enumerate(cells) if contains(c[1:], pt)} for pt in sites]
stars = [{i for i, c in enumerate(edges) if x in c[0]} for x in range(4)]
assert tests == stars + [{0, 1}, {2, 3}, {4, 5}]

# The six distinguished labels are used on their full first projections
# for any tie-breaking, since the three last sites are complementary pairs.
use = [set() for _ in cells]
for point in product(range(4), repeat=4):
    j = next(i for i, c in enumerate(cells) if contains(c, point))
    use[j].add(point)
assert all({x[0] for x in use[i]} == c[0] for i, c in enumerate(edges))
print("Covered 256 words.", sum(map(bool, use)), "nonempty cells.")
projections = [tuple({x[j] for x in words} for j in range(4)) for words in use]
assert all({i for i, c in enumerate(projections) if contains(c[1:], pt)} <= test
           for pt, test in zip(sites, tests, strict=True))

# Test every possible first type on the six labels and every width-two list.
types = [set(i for i in range(6) if mask >> i & 1) for mask in range(64)]
passing = [s for s in types if all(s & w for w in tests)]
assert all(len(s) >= 3 for s in passing)
assert [s for s in passing if len(s) == 3] == sorted(stars, key=lambda s: sum(1 << i for i in s))
minimal = [s for s in passing if len(s) == 3]
lists = [p for p in product(minimal, repeat=4)
         if max(sum(i in s for s in p) for i in range(6)) <= 2]
assert len(lists) == 24 and all(len({frozenset(s) for s in p}) == 4 for p in lists)
print(len(passing), "hitting types,", len(lists), "permitted minimum lists for the seven tests.")


def works(rows, sides):
    return all(len({tuple(row[x] for x in sorted(s)) for row in rows}) == 2 ** len(s)
               for s in sides)


words = list(product(range(2), repeat=4))
pairs = list(combinations(range(4), 2))
assert not any(works(rows, pairs) for rows in combinations(words, 4))
assert works([w for w in words if sum(w) % 2 == 0], pairs)
assert works([w for w in words if w[:2] == w[2:]], box("01", "23"))
print("None of 1820 four-row candidates covers every pair. Parity and the product decoder pass.")
