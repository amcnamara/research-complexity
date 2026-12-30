"""Exact checks of comparison costs and price changes on matching controls."""
from fractions import Fraction
from itertools import combinations, product


def value(weights):
    a, b, c, d = weights
    return max(a+d, b+c)


def winners(weights):
    a, b, c, d = weights
    return {i for i, item in enumerate((a+d, b+c)) if item == value(weights)}


def flags(size):
    # Faces of the product of size segments. A star denotes a free bit.
    vertices = list(product((0, 1), repeat=size))
    faces = list(product((0, 1, "*"), repeat=size))
    hits = set()
    for f in faces:
        face_tight = frozenset((j, x) for j, x in enumerate(f) if x != "*")
        for v in vertices:
            point_tight = frozenset(enumerate(v))
            if face_tight <= point_tight:
                code = tuple(2 if (j, x) in face_tight else int((j, x) in point_tight)
                             for j in range(size) for x in (0, 1))
                assert code not in hits
                hits.add(code)
    assert len(hits) == 4**size <= 3**(2*size)
    return len(hits)


def main():
    tests = 0
    for size in range(1, 9):
        vertices = product((-6, 6), repeat=size)
        for a, b in combinations(vertices, 2):
            mid = tuple((x+y)//2 for x, y in zip(a, b, strict=True))
            gap = sum(value((x, 0, 0, 0))+value((y, 0, 0, 0))-2*value((z, 0, 0, 0))
                      for x, y, z in zip(a, b, mid, strict=True))
            assert gap == 6*sum(x != y for x, y in zip(a, b, strict=True)) > 4
            tests += 1
    print("matching midpoint pairs", tests)
    print("vertex-face incidences", [flags(d) for d in range(1, 7)])
    count = ties = 0
    radius = 3
    scale = Fraction(1, 2*radius+1)
    for price in product(range(-radius, radius+1), repeat=4):
        # Integral shear on the observations, transpose inverse on prices.
        a, b, c, d = price
        newprice = (a, b-3*a, c, d)
        points = ((1, 0, 0, 1), (3, 1, 1, 0))
        values = [sum(x*y for x, y in zip(newprice, p, strict=True)) for p in points]
        assert max(values) == value(price)
        assert {j for j, s in enumerate(values) if s == max(values)} == winners(price)
        assert max(map(abs, newprice)) <= 4*radius
        assert abs(scale*value(price)) < 1
        common = value((d, c, a, b))*10**60
        assert value(price)+common-common == value(price)
        count += 1
        ties += int(len(winners(price)) == 2)
    print("recodings and deletions", count, "ties", ties)


if __name__ == "__main__":
    main()
