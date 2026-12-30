"""Ternary records for an edge joined to a cube, with a shared negative cube."""

from itertools import combinations, product
from math import comb


def sign(x):
    return int(x > 0)-int(x < 0)


def evaluate(p, left, right):
    # Duplicate each hinge to create an open tie on its inactive side.
    u = tuple(max(0, x) for x in p)
    v = tuple(max(0, x) for x in u)
    negative = sum(v)
    edge = max(left, right)
    joined = max(edge, sum(u))
    positive = joined + negative
    assert positive-negative == max(left, right, sum(v))
    record = tuple(map(sign, p+u+(left-right, edge-sum(u))))
    cube = tuple(int(x > 0) for x in p)
    return record, cube


def compatible(record, mask):
    return all(x in (0, y) for x, y in zip(record, mask, strict=True))


def test(r):
    winners = {}
    crossings = set()
    for p in product((-1, 1), repeat=r):
        record, cube = evaluate(p, r+1, r+1)
        assert record[-2:] == (0, 1)
        # Check the coefficients of every compatible negative expression.
        for second in product((-1, 1), repeat=r):
            mask = p+second
            if compatible(record[:-2], mask):
                selected = tuple(int(x == y == 1) for x, y in zip(p, second, strict=True))
                assert selected == cube
        winners[record] = cube
        # A different target wall ties the left endpoint with just one
        # prescribed cube word. It forces strict base signs.
        cross, _ = evaluate(p, sum(cube), -1)
        assert cross[-2:] == (1, 0)
        crossings.add(cross)
    assert len(crossings) == len(winners) == len(set(winners.values())) == 2**r
    distances = set()
    for x, y in combinations(winners, 2):
        opposite = sum(a*b < 0 for a,b in zip(x,y, strict=True))
        different = sum(a != b for a,b in zip(x,y, strict=True))
        assert different == 2*opposite and opposite > 0
        # The indicator polynomial from the biclique bound on each pair.
        assert sum((-1)**j*comb(opposite,j) for j in range(r+1)) == 0
        distances.add(opposite)
    assert distances == set(range(1, r+1))
    return len(winners), max(distances)


if __name__ == "__main__":
    print("records, maximum strict oppositions:", [test(r) for r in range(1, 9)])
