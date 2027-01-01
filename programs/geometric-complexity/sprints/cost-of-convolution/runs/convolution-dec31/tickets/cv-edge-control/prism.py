"""Check only the explicit support inequalities in the signed prism test."""
from itertools import product


def prism(m):
    polygon = [(i, i*(i-1)//2) for i in range(1, m+1)] + [(m, m*m), (1, m*m)]
    tests = 0
    for sx, sy in product((-1, 1), repeat=2):
        for j in range(1, m):
            edges = 0
            for rx, ry in product((-1, 1), repeat=2):
                a, b = sx*j*rx, sy*ry
                if b > 0:
                    winners = (m,) if a > 0 else (m+1,)
                elif a < 0:
                    winners = (0,)
                else:
                    winners = (j-1, j)
                    edges += 1
                u, v = polygon[winners[0]]
                for t, (x, y) in enumerate(polygon):
                    gap = a*(u-x) + b*(v-y)
                    assert gap >= 0 and (gap == 0) == (t in winners)
                    tests += 1
            assert edges == 1
    return tests


def pyramid(d, m):
    """A missing free coordinate denotes a segment to the apex."""
    n = d-1
    words = list(product((0, 1), repeat=n))
    planes = ((0, 1), (2, 3))
    edges = tests = 0
    signs = set()
    for word in words:
        for free in [None] + [i for i, v in enumerate(word) if not v]:
            edges += 1
            i, j = next(plane for plane in planes if free not in plane)
            sign = [2*v-1 for v in word]
            signs.add((sign[i], sign[j]))
            fixed = [a for a in range(n) if a not in (free, i, j)]
            base = [sign[a] if a in fixed else 0 for a in range(n)]
            level = sum(word[a] for a in fixed)
            assert any(base)
            for point in words:
                gap = level - sum(x*b for x, b in zip(point, base))
                assert gap >= 0 and (gap == 0) == all(point[a] == word[a] for a in fixed)
            for t in range(1, m):
                for den in (2, 101):
                    # Scale by den, with perturbation size 1/den before scaling.
                    w = [den*b for b in base]
                    w[i], w[j] = t*sign[i], sign[j]
                    high = den*level + t*word[i] + word[j]
                    apex = high if free is None else den*level-1
                    assert apex <= high and (apex == high) == (free is None)
                    for point in words:
                        gap = high - sum(x*c for x, c in zip(point, w))
                        wins = all(x == y or a == free
                                   for a, (x, y) in enumerate(zip(point, word)))
                        assert gap >= 0 and (gap == 0) == wins
                    tail = w[4:]
                    assert all(abs(c) == den or (c == 0 and a == free)
                               for a, c in enumerate(tail, 4))
                    assert tail.count(0) <= 1 and any(tail)
                    assert 1 + 2 + 1 + tail.count(0) + int(apex != 0) <= 6
                    tests += 1
    assert len(signs) == 4 and edges == 2**n + n*2**(n-1)
    return edges, tests


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    print("signed prism inequalities", sum(prism(m) for m in (4, 8, 16)))
    print("pyramid edges and nearby prices", pyramid(7, 8))
