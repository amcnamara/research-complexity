"""Finite checks of the two-cube identity, sensitivities and conditional sampling."""
from fractions import Fraction as F
from itertools import product


def hinge_values(rows, prices):
    z, r = [], []
    for row, price in zip(rows, prices, strict=True):
        z.append(price + sum(a * b for a, b in zip(row, r, strict=True)))
        r.append(max(0, z[-1]))
    return z, r


def backward(rows, b, mask):
    n = len(b)
    u, t = list(b), [0] * n
    for i in reversed(range(n)):
        t[i] = u[i] * mask[i]
        for j, a in enumerate(rows[i]):
            u[j] += a * t[i]
    return u, t


def compatible(z, mask):
    return all(a == 0 or s == int(a > 0) for a, s in zip(z, mask, strict=True))


def cubes():
    # x and y are the two perfect matching scores of K_2,2.
    # h = (x-y)+ is support after translating by the second matching.
    # r2 - r3 = y - r1, so 2 r1 + r2 - r3 - y = r1.
    rows = [(), (-1,), (1, 0), (2, 1, -1)]
    cap, base = [0, 0, 0, 2], [0, 0, 0, 1]
    for i in (2, 1, 0):
        total = sum(abs(rows[j][i]) * cap[j] for j in range(i + 1, 4))
        base[i], cap[i] = 1 + total, 1 + 2 * total
    labels = list(product((0, 1), repeat=4))
    checked = ties = 0
    for x, y in product(range(-4, 5), repeat=2):
        prices = [x-y, y, -y, -y]
        z, r = hinge_values(rows, prices)
        answers = []
        for last in (1, 2):
            b = base[:3] + [last]
            expected = sum(a * v for a, v in zip(b, r, strict=True))
            answers.append(expected)
            wins = 0
            for m in labels:
                u, t = backward(rows, b, m)
                assert min(u) >= 1 and all(t[i] <= cap[i] for i in range(4))
                got = sum(a * v for a, v in zip(prices, t, strict=True))
                assert got <= expected and (got == expected) == compatible(z, m)
                checked += 1
                wins += got == expected
            assert wins == 2 ** z.count(0)
            ties += wins > 1
        assert answers[1] - answers[0] == max(0, x-y)
    print("endpoint comparisons", checked, "tied systems", ties)


def masks():
    # Fractional resolution is genuinely stronger than choosing one endpoint.
    rows = [(), (0,), (2, -2)]
    for x in (-1, 0, 1):
        z, _ = hinge_values(rows, [x, x, 0])
        for s in (0, F(1, 2), 1):
            m = (int(x > 0), int(x > 0), s)
            assert compatible(z, m)
            u, _ = backward(rows, [-1, 1, 1], m)
            assert (min(u) >= 0) == (s == F(1, 2))
    # The formally bad mask 00 is avoidable at every actual price.
    rows = [(), (1,), (1, 0)]
    b = [-1, 1, 1]
    assert backward(rows, b, (1, 0, 0))[0][0] == -1
    for x, y in product(range(-3, 4), repeat=2):
        z, r = hinge_values(rows, [x, y, -y])
        assert -r[0] + r[1] + r[2] == max(0, x, abs(y))
        assert any(compatible(z, m) and min(backward(rows, b, m)[0]) >= 0
                   for m in product((0, 1), repeat=3))
    print("fractional masks and unreachable strict patterns OK")


def conditional():
    # One comparison, ten bits total, two retained. For each fixed word,
    # iterate masks and weights. Only one offset could keep this word.
    # Check a visible single, pair, and signed combination with register terms.
    stats = []
    for x0, x1, y in product((0, 1), (0, 1), (0, 37, 255)):
        survived = 0
        lost = [0, 0, 0]
        for a, b, flip in product(range(13), range(13), range(256)):
            shift = (y ^ flip) - a*x0 - b*x1
            if not 0 <= shift < 128:
                continue
            survived += 1
            # The constant at all-zero bits is shift minus the flip value.
            k = shift - flip
            e = 1 if flip & 1 else -1
            single = -a*a - 2*k*a
            pair = -2*a*b
            cross = -2*a*e
            reg = -1 - 2*k*e
            assert single == k*k - (k+a)**2
            assert pair == -(k+a+b)**2 + (k+a)**2 + (k+b)**2 - k*k
            assert shift + a*x0 + b*x1 == (y ^ flip)
            for i, val in enumerate((single, pair, single + pair - cross + reg + 1)):
                lost[i] += val == 0
        assert survived == 128 * 13**2
        assert max(lost) * 3 <= survived
        stats.extend(F(n, survived) for n in lost)
    print("conditional loss checks", len(stats), "largest", max(stats))


def flips():
    for m in range(1, 7):
        words = range(2**m)
        subset = [x for x in words if x % 3 == 0]
        mass = sum(2 ** (m - (x ^ flip).bit_count()) for x in subset for flip in words)
        assert mass == len(subset) * 3**m
    print("disjoint-pair mass checked in dimensions 1 to 6")


def margins():
    # Two retained bits, K=6, ell=7 for nine bits. Each conditioned
    # trial has one forced shift. Scale by 8 for the V/8 margin.
    K, M = 6, 128
    trials = 0
    for f, (x0, x1), y in product(range(M), product((0, 1), repeat=2), (0, 77, 127)):
        # A single visible coefficient, a mixed one, and a combination.
        grids = [dict() for _ in range(3)]
        for a, b in product(range(K+1), repeat=2):
            s = (y ^ f) - a*x0 - b*x1
            k, e = s-f, (1 if f & 1 else -1)
            g = -a*a - 2*k*a
            cross = -2*a*b
            other = -2*a*e
            for grid, n in zip(grids, (g, cross, g + cross + other), strict=True):
                grid[a,b] = 8*n + 1
        for grid, direction in zip(grids, ((1,0), (1,1), (1,0)), strict=True):
            a, b = direction
            lead = grid[0,0] - 2*grid[a,b] + grid[2*a,2*b]
            assert abs(lead) >= 8
            assert sum(abs(z) <= 1 for z in grid.values()) <= 4*(K+1)
            assert all(abs(grid[x,y] - 2*grid[x+a,y+b] + grid[x+2*a,y+2*b]) >= 8
                       for x, y in product(range(K+1-2*a), range(K+1-2*b)))
            trials += 1
    print("centered diagonal and mixed margin grids", trials)


def rows():
    tested = 0
    for n in range(1, 6):
        for A, f in product(range(2**n), repeat=2):
            c = (A & f).bit_count()
            eps = [((A >> i) & 1) * (1 - 2*((f >> i) & 1)) for i in range(n)]
            v = [(2-2*c)*e - abs(e) for e in eps]
            u = {(i,j): -2*eps[i]*eps[j] for i in range(n) for j in range(i)}
            assert max(map(abs,v)) <= 3*n
            assert sum(map(abs,v)) + sum(map(abs,u.values())) <= 3*n*n
            for x in range(2**n):
                t = (A & (x ^ f)).bit_count()
                z = [(x >> i) & 1 for i in range(n)]
                value = 2*c - c*c + sum(z[i]*v[i] for i in range(n))
                value += sum(z[i]*z[j]*a for (i,j), a in u.items())
                assert 1 - value == (1-t)**2
                tested += 1
    print("flipped slack checks including loose rows", tested)


if __name__ == "__main__":
    cubes()
    masks()
    conditional()
    flips()
    margins()
    rows()
