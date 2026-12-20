"""Check a sparse-support example for two- and three-row recombinations."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product


def torus(side):
    assert side >= 6 and side % 3 == 0
    cells = list(product(range(side), repeat=2))
    def face(i, j, up):
        vertices = ([(i, j)] if up else [(i+1, j+1)]) + [(i+1, j), (i, j+1)]
        return tuple(sorted(((x % side, y % side) for x, y in vertices),
                            key=lambda v: (v[0] + 2*v[1]) % 3))
    return [[face(i, j, up) for i, j in cells] for up in (True, False)]


def projections(words, i, j):
    return Counter((x[i], x[j]) for x in words)


def groups(words):
    out = defaultdict(list)
    for word in words:
        out[word[0]].append(word)
    return out


def check(side):
    source, target = torus(side)
    assert set(source).isdisjoint(target)
    pairs = list(combinations(range(3), 2))
    assert all(projections(source, i, j) == projections(target, i, j)
               for i, j in pairs)
    assert all(len(projections(source, i, j)) == len(source) for i, j in pairs)
    allowed = {(i, j): set(projections(source, i, j)) for i, j in pairs}
    trials = 0
    for x, y in product(source, repeat=2):
        for site in range(3):
            a, b = list(x), list(y)
            a[site], b[site] = y[site], x[site]
            if all((v[i], v[j]) in allowed[i, j] for v in (a, b) for i, j in pairs):
                assert {tuple(a), tuple(b)} == {x, y}
            trials += 1
    p, q = groups(source), groups(target)
    perms = list(permutations(range(3)))
    assert p.keys() == q.keys()
    for v in p:
        assert len(p[v]) == len(q[v]) == 3
        for i in range(3):
            assert Counter(x[i] for x in p[v]) == Counter(x[i] for x in q[v])
    def lifted(table, orientation, slot, site):
        return [table[v][shift[orientation[slot]]][site]
                for v in p for shift in perms]
    count = 0
    for first, second, i, j in product(perms, perms, range(3), range(3)):
        def crossed(table):
            return Counter((a, b) for slot in range(3)
                           for a, b in zip(lifted(table, first, slot, i),
                                           lifted(table, second, slot, j)))
        assert crossed(p) == crossed(q)
        count += 1
    print(side, "side,", len(source), "upward triangles,", trials,
          "two-row probes,", count, "crossed pair tables")


if __name__ == "__main__":
    for size in (6, 9, 12):
        check(size)
