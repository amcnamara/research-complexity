"""Check the fixed marked readouts in pairs.md with six actual color coordinates."""
from itertools import product
from check import ACTIONS, BASE, LABEL, ID, fixed

EDGES = ((0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (0, 4))


def unit(k):
    return tuple(int(k == i) for i in BASE)


def pair(edge):
    return tuple(int(i in edge) for i in BASE)


def positive(k, edge, color):
    return tuple(x+y for x, y in zip(unit(k), pair(edge))) + (color,)


def test(p, q):
    # Last component encodes a unit color vector, contributing -1 at all six prices.
    def read(k, f, a):
        perm = p if f == (0, 2) else q if f == (0, 4) else ID
        return perm[a] if k == 0 else a

    points = {(k, f, a): positive(k, f, read(k, f, a))
              for k, f, a in product(BASE, EDGES, LABEL)}
    negative = list(product(EDGES, LABEL))
    for e in EDGES:
        i, j = e
        winners = {key for key, r in points.items() if r[i]+r[j]-1 == 2}
        assert winners == set(product(e, [e], LABEL))
        neg = {(f, c) for f, c in negative if pair(f)[i]+pair(f)[j]-1 == 1}
        assert neg == set(product([e], LABEL))
        partners = {(a, b) for a, b in product(LABEL, repeat=2)
                    if any(points[i, e, a] == positive(i, f, c) and
                           points[j, e, b] == positive(j, f, c) for f, c in neg)}
        assert partners == {(a, read(i, e, a)) for a in LABEL}
        assert sorted(read(i, e, a) for a in LABEL) == list(LABEL)
    return sorted(points.values()), len(fixed(p) & fixed(q))


if __name__ == "__main__":
    results = [test(*action) for action in (*ACTIONS, (ID, ID))]
    assert results[0][0] == results[1][0] == results[2][0]
    assert [n for _, n in results] == [2, 0, 6]
    print("180 projected entries, 6 tied edges each, 2 / 0 / 6 shared pure labels")
