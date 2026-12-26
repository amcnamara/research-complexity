"""Fixed-list construction and finite tests of budget and atom charges."""
from fractions import Fraction
from itertools import combinations, product
from math import isqrt


def fixed_list():
    labels = counts = 0
    for n in range(1, 101):
        for D in range(1, n+1):
            d = D-1+D%2
            assert d <= D <= 2*d and d % 2 == 1
            pad = (2*n+1-d)//2
            assert 2*pad + n + n+d == 4*n+1
            for w, y in product(range(n+1), (0, 1)):
                # Count directly by sliding over the ending index.
                # The predicates are positive clips on the actual domain.
                high = max(0, w+d*y)
                if n <= 20 or w in {0, n//2, n}:
                    raw = sum(j < w or (j-d < w and y) for j in range(n+d))
                    assert raw == high
                    labels += 1
                votes = n-w + high + pad
                assert 2*votes-(4*n+1) == (2*y-1)*d
                counts += 1
    print("direct clip counts, fixed vote margins", labels, counts)


def atom_test():
    # Choose log lengths with rational charges and probabilities.
    trials = 0
    for i in range(2, 17, 2):
        h = i*i
        n = 2**h
        low, high = Fraction(1, n), Fraction(1, 2**(h//2))
        charge = low + high*i**3
        price = low + high*h
        assert low < price < charge < low+high*(2**h-1)
        M = 2**(h//2)
        zero = 1-low-high
        assert zero > 0 and M%2 == 0
        assert M*high/M + (4*n+1)*low/(4*n+1) + M*zero/M == 1
        assert charge / low == 1 + M*i**3
        # Same expected cap one. Reallocation changes the charge.
        assert Fraction(i**3, h) == i
        trials += 1
    print("rare budget price identities", trials)
    orders = 0
    for v in range(8, 501):
        n = v*(v-1)//2
        t = 2*(isqrt(n-1)//2+1)
        # The least even integer at least sqrt(n).
        assert (t-2)**2 < n <= t**2
        high, low = Fraction(1, t), Fraction(1, n)
        masses = ((1-low-high)/t, low/(4*n+1), high/t)
        assert 0 < min(masses) <= max(masses) <= Fraction(1,t)
        assert sum(x*m for x, m in zip((t,4*n+1,t), masses)) == 1
        for y in (0,1):
            for D in (1, n//2, n):
                d = D-1+D%2
                votes = (t//2, (4*n+1+(2*y-1)*d)//2, t//2)
                gain = 2*sum(x*m for x, m in zip(votes,masses))-1
                assert gain == (2*y-1)*low*d/(4*n+1)
        orders += 1
    print("native three-cap profiles", orders)


def omit():
    # The best deletion at fixed atom count removes the largest charges.
    cases = 0
    for row in product((0, 1, 2, 8, 16), repeat=5):
        for k in range(6):
            left = sum(sorted(row)[:5-k])
            assert left == min(sum(s) for s in combinations(row, 5-k))
            cases += 1
    print("deletion charges", cases)


if __name__ == "__main__":
    fixed_list()
    atom_test()
    omit()
