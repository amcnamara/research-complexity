"""Finite arithmetic checks for the common fiber and the charged columns."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random


def shattered(family, n):
    return [mask for mask in range(1 << n)
            if len({mask & x for x in family}) == 1 << mask.bit_count()]


def check_signs():
    # Exhaust all families in dimension four, including the empty family.
    for bits in range(1 << 16):
        F = [x for x in range(16) if bits >> x & 1]
        assert len(shattered(F, 4)) >= len(F)
    # Two selectors, their sums, and a mixed measurement.
    rng = Random(107)
    pairs = 0
    vectors = list(product((-1, 1), repeat=8))
    for _ in range(12):
        row = [rng.randrange(-2, 3) for _ in range(8)]
        cells = defaultdict(list)
        for mask, v in enumerate(vectors):
            obs = (sum(v[:4]), sum(v[4:]), sum(a*b for a, b in zip(v, row)))
            cells[obs].append(mask)
        for cell in cells.values():
            if len(cell) < 3:
                continue
            for U in shattered(cell, 8):
                for a, b, c in product((-1, 1), repeat=3):
                    v = [x*c+(a if j < 4 else b) for j, x in enumerate(row)]
                    # Coordinate order of product() is high bit first.
                    pos = sum(1 << (7-j) for j, x in enumerate(v) if x >= 0)
                    x = next(vectors[k] for k in cell if not (k ^ pos) & U)
                    y = next(vectors[k] for k in cell if (k ^ pos) & U == U)
                    assert sum(z*(i-j) for i, j, z in zip(x, y, v)) == 0
                    inside = sum(abs(z) for j, z in enumerate(v) if U >> (7-j) & 1)
                    assert inside <= sum(map(abs, v))-inside
                    pairs += 1
    return (1 << 16), pairs


def centered():
    # Test (30) exactly, in units of the maximum perturbation.
    rng = Random(1213)
    signs = list(product((-1, 1), repeat=5))
    tests = 0
    for _ in range(32):
        cell = rng.sample(signs, rng.randint(1, 32))
        count = len(cell)
        innovations = []
        for j in range(5):
            xi = []
            for x in cell:
                bucket = [y[j] for y in cell if y[:j] == x[:j]]
                xi.append(x[j]-Q(sum(bucket), len(bucket)))
            for other in innovations:
                assert sum(a*b for a, b in zip(xi, other)) == 0
            innovations.append(xi)
        u = []
        for _ in range(5):
            error = [rng.randrange(-16, 17) for x in cell]
            corr = [sum(a*b for a, b in zip(xi, error))/(count*16)
                    for xi in innovations]
            assert sum(x*x for x in corr) <= 1
            u.append(corr)
        total = 0
        for v in signs:
            total += sum((sum(a*b for a, b in zip(v, col))/10)**2 for col in zip(*u))
            tests += 1
        assert total/32 <= Q(1, 20)
    return tests


def split():
    # Integer and half-integer prices, pure and fractional translations.
    tests = 0
    for u in (Q(i, 2) for i in range(7)):
        best = min((u-j)**2 for j in range(4))
        for a, b in product(range(4), repeat=2):
            mean = Q(a+b, 2)
            gap = ((u-a)**2+(u-b)**2)/2-best
            assert gap >= (u-mean)**2-Q(1, 4)
            copies = [(gap, 0) if mask & 1 else (0, gap) for mask in range(8)]
            for omitted in (0, *[1 << k for k in range(8)],
                            *[(1 << k)+(1 << j) for k in range(8) for j in range(k)]):
                kept = [y for i, y in enumerate(copies) if not (omitted >> i) & 1]
                assert tuple(map(min, zip(*kept))) == (0, 0)
                assert min(map(sum, kept)) == gap
                tests += 1
    return tests


def joint():
    # One left-right edge at each of three selectors. The core is 1.
    # Slopes on each group's exact same edge weight use their own grid.
    tests = 0
    for x in (2, 3, 4):
        for pay in product(range(x+1), repeat=3):
            prices = (x-2, 4-x)
            for u, v in product(range(3), repeat=2):
                gaps = [(a-b)**2 for a, b in zip(prices, (u, v))]
                for y in product((0, 1), repeat=3):
                    k = sum(y)
                    for l, r in product((0, 1), repeat=2):
                        given = sum(z*(l*h+r*(x-h)) for z, h in zip(y, pay))
                        exact = 8*(k-1)**2 - x*l*r + given + sum(gaps)
                        if k == 1:
                            i = y.index(1)
                            owner = int(i == 2)
                            loss = pay[i]*l*(1-r)+(x-pay[i])*r*(1-l)
                            paid = gaps[:]
                            paid[owner] += loss
                            assert sum(paid) == exact
                            assert paid[1-owner]-gaps[1-owner] == 0
                            assert sum(paid)-gaps[1-owner] == loss + gaps[owner]
                        else:
                            terms = (8-x, 8*((k-1)**2-1), x*(1-l*r), given)
                            assert min(terms) >= 0 and sum(terms)+sum(gaps) == exact
                        tests += 1
    # Integer word differences cannot cancel a tiny separating coordinate.
    tags = [Q(3*i+j, 10) for i, j in product(range(3), repeat=2)]
    assert len({s+b for s in tags for b in (0, 1)}) == 18
    return tests


if __name__ == "__main__":
    print("families and balanced sign probes", check_signs())
    print("centered perturbations", centered())
    print("split offset tests", split())
    print("joint word tests", joint())
