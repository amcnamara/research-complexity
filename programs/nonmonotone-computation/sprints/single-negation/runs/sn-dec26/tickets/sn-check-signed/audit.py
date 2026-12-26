"""Independent arithmetic checks for the two-bit signed comparison. Python 3."""

from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, isqrt, prod


def paired_choices():
    # One group, two pairs. Each entry may demand 0, demand 1 or be absent.
    def survives(pattern, live, frozen):
        for a in (0, 1):
            pairs = [(frozen, 1 - frozen)] * 2
            pairs[live] = (a, a)
            if all(v is None or v == b
                   for v, b in zip(pattern, pairs[0] + pairs[1])):
                return True
        return False

    counts = [0, 0, 0]
    largest = [Q(0)] * 3
    for pattern in product((None, 0, 1), repeat=4):
        w = sum(pattern[i:i+2] != (None, None) for i in (0, 2))
        p = Q(sum(survives(pattern, j, b) for j, b in product(range(2), repeat=2)), 4)
        assert p <= Q(3, 4)**w
        counts[w] += 1
        largest[w] = max(largest[w], p)
    assert largest == [1, Q(3, 4), Q(1, 2)]
    print("Grouped columns by width:", counts, "maximum survival:", *largest)


def interpolation():
    moments = 0
    for d in range(41):
        xs = [1] + [16*j*j for j in range(1, d+1)]
        weights = [prod((Q(z, z-x) for z in xs if z != x), start=Q(1))
                   for x in xs]
        assert abs(weights[0]) <= Q(8, 7)
        for j in range(1, d+1):
            expected = Q(2*factorial(d)**2, (xs[j]-1)*factorial(d-j)*factorial(d+j))
            assert abs(weights[j]) == expected
        assert sum(map(abs, weights)) < Q(3, 2)
        for k in range(d+1):
            assert sum(a*x**k for x, a in zip(xs, weights)) == int(k == 0)
            moments += 1
    print("Exact interpolation moments:", moments)


def chebyshev(m, x):
    a, b = Q(1), x
    for _ in range(m):
        a, b = b, 2*x*b - a
    return a


def merged(d):
    # Forward differences recover a coefficient shared by all j-subsets.
    # Counting these subsets charges actual support after merging.
    b = 2
    while b**4 < d:
        b += 1
    m = 1 + isqrt(b-1)
    coeffs, costs = [], []
    for i in range(4):
        a = b**i

        def value(t):
            return chebyshev(m, Q(a*(b+1)-2*t, a*(b-1)))

        denominator = value(0)
        assert denominator > 3
        layer = [1-value(j)/denominator for j in range(m+2)]
        col = []
        while layer:
            col.append(layer[0])
            layer = [v-u for u, v in zip(layer, layer[1:])]
        assert col[0] == col[-1] == 0
        coeffs.append(col)
        support = sum(comb(d, j) for j, v in enumerate(col) if v)
        mass = sum(comb(d, j)*abs(v) for j, v in enumerate(col))
        assert support <= m*d**m and mass <= 1+(11*d)**m
        costs.append((support, mass))
    uses = [0]*4
    for t in range(d+1):
        low, mid, high = (t > b**j for j in range(1, 4))
        word = 2*mid + (high or (low and not mid))
        uses[word] += 1
        for i, col in enumerate(coeffs):
            ans = sum(comb(t, j)*v for j, v in enumerate(col))
            # Z = 0 kills every column at all labels. Test Z = 1 here.
            if t == 0:
                assert ans == 0
            elif i == word:
                assert b**i <= t <= b**(i+1)
                assert abs(ans - 1) < Q(1, 3)
    if d == b**4:
        assert all(uses)
    return sum(s for s, _ in costs), sum(mass for _, mass in costs)


def false_words():
    # Collective cancellation need not yield individual witnesses.
    uncertified, wrong = 0, 0
    for u, v, z, y in product((0, 1), repeat=4):
        raw = u*v*z
        total = (u*z - u*(1-v)*z) * (y + (1-y))
        assert total == raw
        if not raw and u*z*y:
            uncertified += 1
        # The single column y with helper equal to the decision passes
        # on the graph but violates the all-label condition.
        helper = u & v & z
        if y == helper:
            assert y == raw
        if not raw and y:
            wrong += 1
    assert (uncertified, wrong) == (1, 7)


def asymmetric():
    # Test a non-symmetric pair that forces two strict descents. The
    # root, first child and first grandchild have weights 2, 1 and 0.
    def word(s):
        return bool(s >> 9), bool(s >> 3)

    shifts = [(9, 18), (3, 6), (1, 2)]
    for level, (w, step) in enumerate(shifts):
        cells = [(1 << w)-1, ((1 << w)-1) << w, ((1 << w)-1) << step]
        labels = [word(sum(c for i, c in enumerate(cells) if mask >> i & 1))
                  for mask in range(1, 8)]
        assert sum(labels[-1]) == 2-level
        assert (len(set(labels)) == 1) == (level == 2)
        if level < 2:
            assert sum(labels[0]) < sum(labels[-1])


if __name__ == "__main__":
    paired_choices()
    interpolation()
    false_words()
    asymmetric()
    sizes = (2, 3, 15, 16, 17, 80, 81, 82, 255, 256, 257, 625, 1296, 4096)
    for d in sizes:
        support, mass = merged(d)
        if d in (16, 81, 625, 4096):
            print("pairs, merged support, mass:", d, support, mass)
    print("Bin and independent label evaluations:", 4*sum(d+1 for d in sizes))
