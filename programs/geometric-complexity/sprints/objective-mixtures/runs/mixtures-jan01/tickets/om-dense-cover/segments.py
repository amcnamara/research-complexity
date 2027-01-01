"""Exact contact witnesses and the nongeneric tie of segments.md."""

from fractions import Fraction
from itertools import combinations


def projections(lists):
    n = len(lists[0])
    marked = {(3*i, 3*i+1): i for i in range(n)}
    out = {}
    for t in combinations(range(3*n), 3):
        marks = [marked[e] for e in combinations(t, 2) if e in marked]
        assert len(marks) <= 1
        out[t] = tuple(sum(p[i] for i in marks) for p in lists)
    assert all(out[3*i, 3*i+1, 3*i+2] == tuple(p[i] for p in lists) for i in range(n))
    return out


def sharp(d):
    z = (0,)*(d+2)
    lists = [z, z[:d]+(1, -1)]
    for i in range(d):
        lists.append(tuple(-int(i == j) for j in range(d))+(1, 1))
    out = projections(lists)
    mid = [(a[-1]+a[-2])//2 for a in lists]
    weights = [Fraction(1, d+1)]*d + [Fraction(1, 2*(d+1))]*2
    assert sum(weights) == 1 and min(weights) > 0
    for p in lists:
        assert sum(a*b for a, b in zip(p, weights)) == 0
    for subset in range(1 << d):
        ids = [j for j, p in enumerate(lists)
               if all(not (subset >> i & 1) or p[i] == 0 for i in range(d))]
        assert set(ids) == {0, 1} | {i+2 for i in range(d) if not (subset >> i & 1)}
        assert max(mid[j] for j in ids) == int(subset != (1 << d)-1)
    # Anchors only decrease the last d readings. Thus taking any positive
    # mixture on them fixes exactly the listed zero faces.
    assert [sum(p[:d]) for p in lists] == [0, 0]+[-1]*d
    return len(out)


def det(u, v):
    return u[0]*v[1]-v[0]*u[1]


def adverse():
    x, y = (1, -1, 1, -1), (-1, -1, 1, 1)
    readings = projections([x, tuple(-i for i in x), tuple(2*i for i in y)])
    images = {(a, b//2) for a, _, b in readings.values()}
    assert images == set(zip(x, y)) | {(0, 0)}
    assert sum(x[:2]) == 0 and sum(y[:2]) == -2
    assert sum(x[2:]) == 0 and sum(y[2:]) == 2
    for a, b, c in combinations(images, 3):
        weights = (det(b, c), det(c, a), det(a, b))
        assert min(weights) <= 0 <= max(weights)
    return len(readings), len(images)


if __name__ == "__main__":
    print("physical triples for 1 to 12 anchors:", sum(sharp(i) for i in range(1, 13)))
    print("tie example, physical triples and images:", *adverse())
