"""Finite subroutine checks for j20-depend-quartic-product-sampler, not a large-n run."""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, comb, prod


def cutoff(u):
    return (1-10*u**3+15*u**4-6*u**5,
            -30*u**2+60*u**3-30*u**4,
            -60*u+180*u**2-120*u**3)


def test_cutoff():
    assert cutoff(0) == (1, 0, 0) and cutoff(1) == (0, 0, 0)
    for i in range(129):
        u = Q(i, 128)
        value, slope, curvature = cutoff(u)
        assert 0 <= value <= 1 and -2 <= slope <= 0 and abs(curvature) <= 6
        assert value + cutoff(1-u)[0] == 1
    return 129


def exponential_weight(c, bits):
    # Exact recurrence, rounded nonnegative dyadic numerator.
    degree = ceil(8*c) + bits + 4
    y = Q(1)
    for k in range(degree, 0, -1):
        y = 1 - c*y/k
    return round((1 << bits) * min(1, max(0, y)))


def thresholds(weights, bits):
    total = sum(weights)
    prefix = 0
    for w in weights:
        prefix += w
        yield (prefix << bits) // total


def test_grid():
    # Coarse grids so all bit strings can be checked, including zero weights.
    trials = 0
    for radius, scale in [(2, 4), (3, 7), (6, 3)]:
        grid = [Q(i, scale) for i in range(-radius*scale, radius*scale+1)]
        weights = [exponential_weight(x*x/2, 24) for x in grid]
        assert weights == weights[::-1] and max(weights) == 1 << 24
        with localcontext() as ctx:
            ctx.prec = 60
            for x, w in zip(grid, weights):
                r = Decimal(x.numerator)/x.denominator
                assert abs((-r*r/2).exp()*(1 << 24) - w) <= 1
        for bits in (4, 7, 12):
            levels = list(thresholds(weights, bits))
            counts = Counter(next(i for i, y in enumerate(levels) if y > u)
                             for u in range(1 << bits))
            for i, w in enumerate(weights):
                assert abs(Q(w, sum(weights)) - Q(counts[i], 1 << bits)) < Q(1, 1 << bits)
            trials += sum(counts.values())
    return trials


def string(j, b, length, signs):
    """Bits packed low to high. Diagonals have indices 0,...,length+b-2."""
    result = signs >> (length+b-1)
    for c in range(b):
        if (j >> c) & 1:
            result ^= (signs >> (b-1-c)) & ((1 << length)-1)
    return result


def component(r):
    # Arbitrary correlated functions of r supply three valid dyadic biases.
    bias = [Q((r*r+3*r+i*r+i*i) % 9-4, 4) for i in (0, 1, 2)]
    density = tuple(prod(1+x*y for x, y in zip(word, bias))
                    for word in product((-1, 1), repeat=3))
    assert min(density) >= 0 and sum(density) == 8
    assert sum(x*x for x in density) == 8*prod(1+y*y for y in bias)
    return density


def test_addresses():
    seeds = cells = 0
    for length, b in ((1, 4), (2, 2), (3, 2), (2, 3), (3, 3)):
        m, size = 1 << b, 1 << length
        total = 1 << (2*length+b-1)
        rows = [component(r) for r in range(size)]
        mean = [sum(col)/size for col in zip(*rows)]
        centered = [[a-y for a, y in zip(row, mean)] for row in rows]
        target = sum(x*x for row in centered for x in row)/size
        hist = {p: Counter() for p in combinations(range(m), 2)}
        errors = []
        for signs in range(total):
            values = [string(j, b, length, signs) for j in range(m)]
            for (j, k), counter in hist.items():
                counter[values[j], values[k]] += 1
            errors.append(sum((sum(c)/m)**2 for c in zip(*(centered[r] for r in values))))
        for counter in hist.values():
            assert len(counter) == size*size and set(counter.values()) == {total//size**2}
            cells += len(counter)
        assert sum(errors)/total == target/m
        assert errors[0] > target/m  # all-zero seed need not attain the mean
        seeds += total
    return seeds, cells


def test_budget():
    for logn in range(64, 1025, 7):
        n = 1 << logn
        m = 1 << (logn+logn%2)
        t2 = Q(1, 1 << (2*ceil(Q(logn, 64))))
        b = ceil(100*n*t2)
        L = ((n+1)**80 - 1).bit_length()
        K = 16*m*(logn+1)
        B = K*n*L
        assert 2*B+b-1 <= comb(n-1, 3)
        assert Q(b, 2) > 33*n*t2  # log 2 > 1/2
        assert K*n*(n+2) <= n**5
    return len(range(64, 1025, 7))


if __name__ == "__main__":
    print("cutoff points", test_cutoff())
    print("grid inputs", test_grid())
    print("seeds and pair cells", test_addresses())
    print("bit budgets", test_budget())
