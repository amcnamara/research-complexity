"""Exact tests for simultaneous.md, with no circuit or optimizer search."""
from itertools import combinations, product



def readings():
    # Two modes with two bits each. Every coefficient has two private pairs.
    groups = [((0, 1, 2), (3, 4, 5)), ((0, 3, 6), (1, 4, 7))]
    pairs = list(combinations(range(8), 2))
    rows = []
    for left, right in groups:
        rows += [set(combinations(group, 2)) for group in (left, right)]
        rows.append({tuple(sorted((x, y))) for x in left for y in right})
    private = [sorted(e for e in row if sum(e in r for r in rows) == 1)
               for row in rows]
    bases = [[choices[k] for choices in private] for k in range(2)]
    assert not set(bases[0]).intersection(bases[1])
    tests = 0
    for basis in bases:
        for i, e in enumerate(basis):
            assert [e in row for row in rows] == [i == j for j in range(len(rows))]
        # Check the reading map also on signed combinations and pinned data.
        for coeff in product((-1, 0, 1), repeat=len(rows)):
            w = dict(zip(basis, coeff))
            for i, (left, right) in enumerate(groups):
                a, b, c = coeff[3 * i:3 * i + 3]
                for x, y in product(range(2), repeat=2):
                    data = [x if v in left else y if v in right else 0 for v in range(8)]
                    assert sum(w.get((k, l), 0) * data[k] * data[l] for k, l in pairs) == (
                        a * x + b * y + c * x * y)
                    tests += 1
    return tests


def decouple():
    # For uniform bits count all rectangles. Includes arbitrary signs on the
    # cross terms and a pure term on each side.
    bits = list(product(range(2), repeat=3))

    def cross(x, y):
        return (x[0]*y[0] - x[1]*y[2], x[2]*y[0] + x[0]*y[1])

    def zero(x, y):
        a, b = cross(x, y)
        return (a + x[0]*x[2], b - y[1]*y[2]) == (0, 0)

    single = sum(zero(x, y) for x, y in product(bits, repeat=2))
    corners = mixed = 0
    for x, u, y, v in product(bits, repeat=4):
        rect = all(zero(i, j) for i in (x, u) for j in (y, v))
        diff = cross(tuple(a-b for a, b in zip(x, u)),
                     tuple(a-b for a, b in zip(y, v))) == (0, 0)
        assert not rect or diff
        corners += rect
        mixed += diff
    assert single**4 <= corners * len(bits)**4 <= mixed * len(bits)**4
    return single, corners, mixed


def separation():
    # The mode penalties from the placement. d is the enable bit.
    for x, y, z, d in product(range(2), repeat=4):
        proxy = x - 2*x*y + d*y + 2*(1-d)*x
        relay = d*(x+y) + 5*z - 3*d*z - 2*z*(x+y)
        assert min(proxy, relay) >= 0
        assert (proxy == 0) == (x == y if d else x == 0)
        assert (relay == 0) == (x == z == y if d else z == 0)
    # Distinct hinge walls, nonempty positive subsets, rational test z=S/j.
    m, count, walls = 8, 12, set()
    for x in product((-1, 1), repeat=m):
        S = sum(max(0, xi) for xi in x)
        if S == 0:
            continue
        for j in range(1, count + 1):
            assert sum(j*S == k*S for k in range(1, count + 1)) == 1
            walls.add(tuple(int(xi > 0) for xi in x) + (-j,))
    assert len(walls) == count * (2**m - 1)
    return len(walls)


if __name__ == "__main__":
    print("disjoint subspaces, evaluations", readings())
    print("zeros, rectangles, mixed zeros", *decouple())
    print("distinct hinge directions", separation())
