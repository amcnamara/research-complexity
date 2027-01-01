"""Integer checks of the stability inequalities on fixed finite patterns.

No lift or certificate for a target is sought here. The payment entries below
are scalar tests of the transfer and threshold implications.
"""

from itertools import combinations, permutations, product
from math import prod


def increments():
    # Signed sums over the three initial labels. Exhaust all endpoint errors.
    # The scale of the constant and the position coefficients cancels out.
    orders = list(permutations(range(3)))
    signs = (1, -1, -1, 1, 1, -1)
    assert orders[2] == (1, 0, 2) and orders[-1] == (2, 1, 0)
    for i, j in product(range(3), repeat=2):
        assert sum(s * int(v[j] == i) for v, s in zip(orders, signs)) == 0
    ab, ac = 10**80, 10**80 + 1
    pred = [sum((0, ab, ac)[j] for j in v[:v.index(0)]) for v in orders]
    assert sum(a * s for a, s in zip(pred, signs)) == ac - ab
    tests = 0
    for vals in product((-1, 1), repeat=12):
        d = [v - u for u, v in zip(vals[::2], vals[1::2])]
        assert abs(sum(a * s for a, s in zip(d, signs))) <= 12
        tests += 1
    print("six-order endpoint signs", tests)


def runs():
    # Positions already follow the active order. Test every payload and every
    # extremal sign assignment to the chain errors. Unit error is the scale.
    tests = 0
    for m in range(3, 9):
        c = -(10**45 + m)
        C = {(j, i): c + 24 * (-1)**(j + i) for j, i in combinations(range(m), 2)}
        prev = [sum(C[j, i] for j in range(i)) for i in range(m)]
        for bits in product((0, 1), repeat=m):
            S = [i for i in range(m) if bits[i]]
            inv = [(j, i) for i in S for j in range(i) if not bits[j]]
            h = len(inv)
            assert 2 * h == sum(2 * i + 1 for i in S) - len(S)**2
            starts = [i for i in S if i == 0 or not bits[i-1]]
            ends = [i+1 for i in S if i == m-1 or not bits[i+1]]
            assert len(starts) == len(ends) <= h + 1
            pair = sum(C[j, i] for j, i in combinations(S, 2))
            crossing = sum(C[j, i] for j, i in inv)
            for p in product((-1, 1), repeat=m+1):
                linear = sum(p[i+1] - p[i] - prev[i] for i in S)
                g = p[0] + linear + pair
                telescope = sum(p[j] - p[i] for i, j in zip(starts, ends))
                assert g == p[0] + telescope - crossing
                assert abs(g + c*h) <= (29*h if h else 1)
                tests += 1
    print("chain and payload signs", tests)


def payment_case(n, divisor, phase, dilation):
    # Columns 0, 1, 2. Column 0 wins. Column 1 is a common zero for rows
    # zero and one at the anchor, even though its overall deficit is huge.
    # Column 2 lacks that zero. All quantities use U integer units per one.
    b = 5
    radius = 8 * b
    U = radius * 1024 * b**2 * n**2
    shift = U * 10**90
    gaps = (0, 0, 2, 6, 12, 2 * n**2)
    true, raw, repaired = {}, {}, {}
    for x, gap in enumerate(gaps):
        for q in range(3):
            total = gap * U + q * shift
            base = gap * U // (2 * divisor) + (q == 2) * shift
            extra = int(q == 1 and x != 0)
            first = base * int((x + q + phase) % 2 == 0)
            third = total - base - extra
            tiny = int(third > 0)
            y = (first + extra, base - first, tiny, third // 2, third - tiny - third // 2)
            assert min(y) >= 0 and sum(y) == total
            # The first two errors cancel on their component except for
            # removal of extra. Also change one unrelated row at a tight cell.
            sign = int(q < 2 and x == 0)
            p = (y[0] - extra - sign, y[1] + sign, y[2] - (radius - 2) * sign,
                 y[3], y[4])
            z = p[:-1] + (total - sum(p[:-1]),)
            assert sum(z) == total and sum(z[:2]) == base
            true[x, q], raw[x, q], repaired[x, q] = y, p, z

    def errors(table):
        return [max(abs(table[u][i] - true[u][i]) for u in true) for i in range(b)]

    assert raw[0, 0][0] < 0 and raw[0, 0][2] < 0
    assert sum(errors(raw)) == radius and sum(errors(repaired)) <= 2 * radius
    eta = sum(errors(repaired)[:2])
    mass = sum(true[2, 0][:2])
    assert b * mass >= U and eta * U <= 2 * radius * mass
    assert sum(true[0, 1][:2]) == sum(true[0, 0][:2]) == 0
    # Without the anchor, an additive offset is invisible to mixed tests.
    assert sum(true[0, 2][:2]) > 4 * eta
    # Multiplication of one raw slack by dilation and inverse scaling of
    # its multiplier leaves the payment unchanged. Use integer comparisons.
    scale = (dilation, 1)
    old = [[scale[i] * true[x, 1][i] for x in range(len(gaps))] for i in range(2)]
    sizes = [max(row) for row in old]
    keep = [i for i in range(2) if 4 * b * sizes[i] >= mass * scale[i]]
    assert all(sizes[i] <= 4 * b * n**2 * mass * scale[i] for i in range(2))
    assert all(sizes[i] > 0 for i in keep)
    common = prod(sizes[i] for i in keep)
    for x, gap in enumerate(gaps):
        f = sum(true[x, 1][:2])
        assert abs(f - sum(true[x, 0][:2])) <= 4 * eta
        assert (2 * f >= mass) if gap else (f <= 4 * eta)
        score = sum(old[i][x] * (common // sizes[i]) for i in keep)
        assert (16 * b * n**2 * score >= common) == (gap > 0)


def local_payments():
    tests = 0
    for args in product((4, 16, 127), (1, 5), (0, 1), (1, 10**90)):
        payment_case(*args)
        tests += 1
    print("signed payment and anchor tests", tests)


def filters():
    # Exact threshold test with weights just below and at the cutoff.
    b, n = 4, 5
    K = 4 * b * n**2
    cut_den = 4 * K
    weight_den = 8 * b
    profile_den = 2 * cut_den
    checks = [0, 0]
    for weights in product((0, 1, 2, K * weight_den), repeat=b):
        for profile in product((0, 1, 2, profile_den), repeat=b):
            val = sum(a * p for a, p in zip(weights, profile))
            kept = sum(p for a, p in zip(weights, profile) if a >= 2)
            unit = weight_den * profile_den
            if val * 1024 * b**2 * n**2 <= 8 * unit:
                assert kept * cut_den < profile_den
                checks[0] += 1
            if 2 * val >= unit:
                assert kept * cut_den >= profile_den
                checks[1] += 1
    print("threshold tests on tight and paid entries", *checks)


if __name__ == "__main__":
    increments()
    runs()
    local_payments()
    filters()
