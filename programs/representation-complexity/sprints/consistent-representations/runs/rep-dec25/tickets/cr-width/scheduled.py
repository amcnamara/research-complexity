"""Exact small controls for scheduled.md. Only the Python standard library is used."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial, isqrt, log, prod, sqrt


def root(x):
    """Enclosing dyadics. All arguments are positive rationals."""
    scale = 2**500
    floor = isqrt((x.numerator * scale**2) // x.denominator)
    return F(floor, scale), F(floor + 1, scale)


def weights(r, j):
    z = F(1, 2**j)
    nodes = [F(1, 2**i) for i in range(1, r + 1)]
    return [prod((z - y) / (x - y) for y in nodes if y != x) for x in nodes]


def interpolated(r, j):
    low = high = 0
    for i, w in enumerate(weights(r, j), 1):
        a, b = root(1 - F(1, 2**i))
        low += min(w*a, w*b)
        high += max(w*a, w*b)
    return low, high


def grids():
    n = 0
    for r in range(3, 20, 2):
        delta = F(1, 2**(r*(r-1)//2))
        for j in range(1, r+1):
            assert weights(r, j) == [int(i == j) for i in range(1, r+1)]
        for j in range(r+1, r+65):
            low, high = interpolated(r, j)
            f, g = root(1 - F(1, 2**j))
            assert 0 < low <= high < f and g - low < delta
            assert 0 < 1 - F(1, 2**j) - high**2 <= 1 - F(1, 2**j) - low**2 < 2*delta
            n += 1
    assert interpolated(2, 3)[0] > root(F(7, 8))[1]  # even order overshoots
    print(n, "strict dyadic underestimates and one overshoot")


def labels(m, r):
    residual = []
    for weight in range(r, m+1):
        lo, hi = interpolated(r, weight+1)
        # Use the lower endpoint for a finite surrogate at non-node points.
        p = (1 - F(1, 2**(weight+1)) - lo**2) / 2**m
        assert p > 0 and hi - lo < F(1, 2**400)
        residual += [p] * comb(m, weight)
    mass = sum(residual, F(0))
    assert mass <= F(2, 2**(r*(r-1)//2))
    return [1-mass] + residual


def pruning():
    dist = [labels(m, 3) for m in (3, 4, 5, 5)]
    joint = [prod(p) for p in product(*dist)]
    assert sum(joint) == 1
    entropy = lambda p: -sum(float(x)*log(float(x)) for x in p)
    h = sum(map(entropy, dist))
    assert abs(h - entropy(joint)) < 1e-11
    sizes = []
    for delta in (0.0001, 0.001, 0.01, 0.1):
        keep = [p for p in joint if -log(float(p)) <= h/delta]
        assert 1 - sum(keep) <= delta and log(len(keep)) <= h/delta
        sizes.append(len(keep))
    print("four-block label support", len(joint), "retained", sizes)


def split_tests():
    for m in range(1, 20):
        a = F(1, 2) * F(3, 4)**(m-1)
        cell = [[F(0), F(0)] for _ in (0, 1)]
        for i, j in product(range(2), range(m)):
            p = F(comb(m-1, j), 2**m)
            y = F(1, 2**(1+i+j))
            cell[i][0] += p * (1-y)
            cell[i][1] += p * y
        assert sum(map(sum, cell)) == 1
        assert cell[0][0]*cell[1][1] - cell[1][0]*cell[0][1] == -a/8
        assert abs(sqrt(cell[0][0]*cell[1][1]) - sqrt(cell[1][0]*cell[0][1])) >= float(a)/8
        for h in range(1, m+1):
            u = [2**(h+1) - 2**(h-i) for i in range(h+1)]
            d = 2**(2*h+1) - 3**h
            assert sum(comb(h, i)*x for i, x in enumerate(u)) == d
            assert F(d, 2**(m+h+1)) >= F(1, 2**(m-h+1))
    for j in range(1, 129):
        lens = [(i & -i).bit_length() for i in range(1, j+1)]
        assert sum(lens) + j <= 3*j
        for m in range(1, 10):
            assert F(j, 2**m) - 1 <= lens.count(m) <= F(j, 2**(m-1))
    print("19 coarsenings, 190 event masses, 128 schedules")


def convolution(a, b):
    out = defaultdict(int)
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            out[i+k, j+l] += x*y
    return out


def critical_value(f, minimizer):
    """Quadratic on a chosen face. Form det(y I - M(u)) over the integers."""
    n = len(minimizer)
    d = 2
    basis = list(product(range(d), repeat=n))
    norm = sum(map(abs, f.values()))
    bound = factorial(len(basis)) * (1 + norm * (d*norm)**(d+n))**len(basis)
    value = sum(c*prod(x**e for x, e in zip(minimizer, mask)) for mask, c in f.items())
    assert value > 0
    for i in range(n):
        assert sum(c*mask[i]*prod(x**(e-int(q == i)) for q, (x, e) in
                   enumerate(zip(minimizer, mask))) for mask, c in f.items() if mask[i]) == 0

    def reduce_term(mask, coeff, degree, row):
        if all(i < d for i in mask):
            row[basis.index(mask)][degree, 0] -= coeff
            return
        i = next(i for i in range(n) if mask[i] >= d)
        for term, c in f.items():
            if term[i]:
                a = tuple(mask[j]+term[j]-(d+1)*int(i == j) for j in range(n))
                assert min(a) >= 0 and sum(a) < sum(mask)
                reduce_term(a, -coeff*c*term[i], degree+1, row)

    matrix = []
    for i, b in enumerate(basis):
        row = [defaultdict(int) for _ in basis]
        row[i][0, 1] = 1
        for mask, coeff in f.items():
            reduce_term(tuple(x+y for x, y in zip(b, mask)), coeff, 0, row)
        matrix.append(row)
    det = defaultdict(int)
    for perm in permutations(range(len(basis))):
        parity = sum(x > y for i, x in enumerate(perm) for y in perm[i+1:])
        term = {(0, 0): (-1)**parity}
        for i, j in enumerate(perm):
            term = convolution(term, matrix[i][j])
        for key, c in term.items():
            det[key] += c
    top = max(i for (i, j), c in det.items() if c)
    assert sum(c*value**j for (i, j), c in det.items() if i == top) == 0
    assert sum(map(abs, det.values())) <= bound and value * bound >= 1
    return str(value)


if __name__ == "__main__":
    grids()
    pruning()
    split_tests()
    # (x+y-1)^2 + (x-2y)^2 + x^2 + 1, an edge restriction, and a vertex.
    print("critical values", critical_value(
        {(2, 0): 3, (0, 2): 5, (1, 1): -2, (1, 0): -2, (0, 1): -2, (0, 0): 2},
        (F(3, 7), F(2, 7))),
        critical_value({(2,): 5, (1,): -4, (0,): 3}, (F(2, 5),)),
        critical_value({(): 5}, ()))
