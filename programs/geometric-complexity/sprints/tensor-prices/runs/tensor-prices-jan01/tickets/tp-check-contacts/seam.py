"""Exact controls for a distinct-winner body and two adjacent flags, n = 36.
Only the active word coordinates are enumerated. No lift search is performed.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def bits(labels):
    return sum(1 << i for i in labels)


def loss(mask, word):
    s, t, active = word
    j = (mask & active).bit_count()
    return t * (1 - s) + (s - t) * j + comb(j, 2)


def marks(r):
    # Change the order within the single-swap layer. Group first by the
    # omitted core label. Include all earlier replacement labels for it.
    base, extra = range(r), range(r, 3 * r)
    core = bits(base)
    yield core, (0, 1, 0)
    for i in base:
        for j in extra:
            yield core ^ (1 << i) ^ (1 << j), (0, 1, (1 << i) | bits(range(r, j)))
    pairs = list(map(bits, combinations(extra, 2)))
    for holes in map(bits, combinations(base, 2)):
        yield core ^ holes ^ pairs[0], (0, 1, holes)
    for pair in pairs[1:]:
        yield core ^ 3 ^ pair, (0, 0, pair)


def check_triangle(rows, masks):
    # On Q = negative pair hull, a pure row has its own unique winner.
    # Check every geometric prefix against all vertices, not just the marks.
    scores = dict.fromkeys(masks, 0)
    for i, (a, w) in enumerate(rows):
        assert loss(a, w) == 1 and all(loss(b, w) == 0 for b, _ in rows[:i])
        for b in masks:
            pure = comb((b & a).bit_count(), 2)
            assert (pure == 3) == (a == b)
            scores[b] = 7 * scores[b] + pure
        assert [b for b in masks if scores[b] == max(scores.values())] == [rows[0][0]]


def flag(rows, masks):
    # Face through a prefix: intersect the zero sets of all later words.
    face = set(masks)
    faces = []
    for a, w in reversed(rows):
        assert a in face
        faces.append(frozenset(face))
        face = {b for b in face if loss(b, w) == 0}
    assert not face
    return list(reversed(faces))


def seam():
    n, r, k = 36, 3, 9
    masks = list(map(bits, combinations(range(k), r)))
    rows = list(marks(r))
    assert len(rows) == comb(k, 2)
    swap = rows[:-2] + rows[-2:][::-1]
    for order in (rows, swap):
        check_triangle(order, masks)
    flags = [flag(order, masks) for order in (rows, swap)]
    assert [i for i, (a, b) in enumerate(zip(*flags)) if a != b] == [len(rows) - 2]
    print(f"{len(masks)} distinct pure winners, two triangles of length {len(rows)}")

    # Test just these neighboring simplices. A segment with vertex scores
    # w_p and w_q separates their two penultimate barycenters.
    words = list(product(range(2), range(2), range(1 << k)))

    def mean(face):
        return {w: F(sum(loss(b, w) for b in face), len(face)) for w in words}

    mid = [mean(f[-2]) for f in flags]
    low, high = mean(flags[0][0]), mean(flags[0][-1])
    scores = rows[-2][1], rows[-1][1]
    assert all(z[scores[0]] == z[scores[1]] for z in (low, high))
    gap = mid[0][scores[0]]
    for i, z in enumerate(mid):
        assert z[scores[i]] == gap > 0 and z[scores[1-i]] == 0
    C = max(F(1), max(abs(mid[0][w] - mid[1][w]) / gap for w in words))
    eps = F(1, 13)
    columns = 2 * 2**n  # charge even the repeated inactive-bit columns
    scale = max(2*C / eps, 2*C * columns)
    fee = 2*C / scale
    assert columns * fee <= 1
    count = ties = zero_losers = 0
    signs = set()
    for side, shared, t in product(range(2), (low, high), (0, F(1, 2**300), F(1, 7), 1)):
        values = {x: (1-t)*shared[x] + t*mid[side][x] for x in words}
        for q in range(2):
            deficit = max(values[z] for z in scores) - values[scores[q]]
            assert deficit == (t*gap if q != side else 0)
            for x, m in values.items():
                payment = (1-t)*shared[x] + t*mid[q][x]
                actual = m + scale*deficit
                approx = payment + (scale-C)*deficit
                assert (1-eps)*actual <= approx <= actual
                if not deficit:
                    assert payment == actual
                    ties += (t == 0)
                else:
                    signs.add((m > payment) - (m < payment))
                    zero_losers += (m == 0 and payment > 0)
                atom = (actual - approx) / fee
                assert 0 <= atom <= actual and approx + fee * atom == actual
                count += 1
    assert zero_losers and signs == {-1, 0, 1}
    print(f"gap={gap}, C={C}, dilation={scale}, correction weight={fee * columns}")
    print(f"{count} checks with repeats, {ties} on exact seams, "
          f"{zero_losers} losing cells with zero word loss and positive payment")


if __name__ == "__main__":
    seam()
