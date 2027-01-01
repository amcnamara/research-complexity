"""Exact checks for opposite copies, the zero set and the signed ray counts."""
from collections import Counter
from itertools import combinations, product


def dot(x, l):
    i, s = l
    return x[i] * s


def mono(labels, tri, x):
    return int(len({dot(x, labels[j]) for j in tri}) == 1)


def test(labels):
    m = max(i for i, s in labels)+1
    ids = range(len(labels))
    words = list(product((-1, 1), repeat=m))
    tight = []
    checks = 0
    for tri in combinations(ids, 3):
        values = [mono(labels, tri, x) for x in words]
        if not sum(values):
            tight.append(tri)
        for w, v in zip(words, values):
            unsigned = len({labels[i][0] for i in tri}) == 3 and v
            d = 4*sum(values) - len(words)*v
            assert d >= 0 and (d == 0) == bool(not sum(values) or unsigned)
            checks += 1
    edges = list(combinations(ids, 2))
    anchor = Counter()
    for i, t in enumerate(tight):
        for a in combinations(t, 2):
            anchor[a] += 1 << i
    assert set(anchor) == set(edges) and len(set(anchor.values())) == len(edges)
    order = sorted(edges, key=anchor.get)
    for tri in combinations(ids, 3):
        if len({labels[j][0] for j in tri}) < 3:
            continue
        # Check the correction with reference 0 and one fixed tight atom.
        f = tight[0]
        change = Counter({tri: 1, f: -1})
        for c, atom in ((1, f), (-1, tri)):
            for i in atom:
                if not i:
                    continue
                pair = next((a, b) for a, b in edges if 0 not in (a, b) and i not in (a, b)
                            and labels[a][0] == labels[b][0] and labels[a][1] != labels[b][1])
                change[tuple(sorted((*pair, i)))] += c
                change[tuple(sorted((*pair, 0)))] -= c
        delta = Counter()
        assert sum(change.values()) == 0
        assert all(sum(c for row, c in change.items() if i in row) == 0 for i in ids)
        assert all(row in tight or row == tri for row in change)
        for row, c in change.items():
            for a in combinations(row, 2):
                delta[a] += c
        assert sorted(edges, key=lambda a: 64*anchor[a]+delta[a]) == order
    return len(tight), checks


def orientations():
    vertices = list(range(6))
    words = list(product((-1, 1), repeat=6))
    triples = list(product(range(2), range(2, 4), range(4, 6)))
    count = 0
    for mask in range(1, 1 << len(triples)):
        edges = set()
        for i, t in enumerate(triples):
            if (mask >> i) & 1:
                edges.update(combinations(t, 2))
        components = list(map(set, ([j] for j in vertices)))
        for a, b in edges:
            x = next(c for c in components if a in c)
            y = next(c for c in components if b in c)
            if x != y:
                x.update(y)
                components.remove(y)
        kinds = Counter(tuple(x[a]*x[b] for a, b in sorted(edges)) for x in words)
        assert set(kinds.values()) == {2**len(components)}
        count += 1
    return count


if __name__ == "__main__":
    for sizes in ((2, 2, 2), (3, 2, 2, 2), (4, 3, 3, 2, 2), (2,)*6):
        print(sizes, test([(i, (-1)**s) for i, n in enumerate(sizes) for s in range(n)]))
    print("orientation supports", orientations())
