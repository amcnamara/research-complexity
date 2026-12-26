"""Finite checks of the large and small link arguments. No numerical minimization."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb


def weak_links():
    # Independent positive scalings and permutations are harmless.
    def ratio(a, b, c, d):
        return a * d / (b * c)

    checks = 0
    for i in range(201):
        t = Q(i, 50)
        raw = t + 1, t + 2, t + 2, t + 4
        assert ratio(*raw) == 1 + t / (t + 2)**2 <= Q(9, 8)
        for flip, transpose in product((0, 1), repeat=2):
            x, y, z, w = raw
            if flip:
                x, y, z, w = z, w, x, y
            if transpose:
                x, y, z, w = x, z, y, w
            a, b, c, d = 6*x, 10*y, 21*z, 35*w
            assert ratio(a, b, c, d) == ratio(x, y, z, w)
            # Recover the row and column scalings by matching three entries.
            assert (c / z) * ((b / y) / (a / x)) * w == d
            checks += 1
    return checks


def runs():
    checks = 0
    for length in range(1, 11):
        for a in (Q(3, 2), Q(2), Q(7), Q(1000)):
            tail = 0
            for s in product((0, 1), repeat=length):
                walls = sum(x != y for x, y in zip(s, s[1:]))
                if walls:
                    tail += a**(-walls)
            n = length - 1
            assert tail == 2 * ((1 + 1/a)**n - 1)
            if n * n * n <= a*a:
                assert tail <= 4 * n / a
            checks += 1
    return checks


def residual():
    # t-prefix alphabets with q choices. Count ordered pairs and classes.
    checks = 0
    for q, t in ((2, 3), (3, 2), (4, 2)):
        N = q**t
        words = list(product(range(q), repeat=t))
        classes = {}
        for u, v in product(words, repeat=2):
            key = tuple(tuple(sorted(pair)) for pair in zip(u, v))
            classes[key] = classes.get(key, 0) + 1
        assert len(classes) == comb(q+1, 2)**t
        assert sum(n == 1 for n in classes.values()) == N
        for m in range(1, N):
            bound = sum((m*n + (n == 1))**2 for n in classes.values())
            assert bound <= (N**3+N)**2
            checks += 1
    return checks


def deformation():
    # One variable example F = (x^2 - 1)^2 + x^2, with minimum 3/4.
    # Reduction x^5 = -4 t x^3 + 2 t x. Check the five rows on powers
    # 1,...,x^4 and the leading coefficient in t of det(YI - M(t)).
    rows = []
    for i in range(5):
        row = [{} for _ in range(5)]
        def reduce_term(d, e, c):
            if d >= 5:
                reduce_term(d - 2, e + 1, -4*c)
                reduce_term(d - 4, e + 1, 2*c)
            else:
                term = (e, 0)
                row[d][term] = row[d].get(term, 0) - c
        for j, c in ((0, 1), (2, -1), (4, 1)):
            reduce_term(i+j, 0, c)
        row[i][0, 1] = 1
        rows.append(row)
    det = {}
    for p in permutations(range(5)):
        inversions = sum(p[i] > p[j] for j in range(5) for i in range(j))
        terms = {(0, 0): (-1)**inversions}
        for i, j in enumerate(p):
            new = {}
            for (a, b), c in terms.items():
                for (u, v), w in rows[i][j].items():
                    key = a+u, b+v
                    new[key] = new.get(key, 0) + c*w
            terms = new
        for key, c in terms.items():
            det[key] = det.get(key, 0) + c
    assert det[0, 5] == 1
    high = max(e for (e, _), c in det.items() if c)
    lead = {d: c for (e, d), c in det.items() if c and e == high}
    assert high > 0 and lead
    assert sum(c * Q(3, 4)**d for d, c in lead.items()) == 0
    return high, sorted(lead.items())


if __name__ == "__main__":
    print("links", weak_links(), "tails", runs(), "residuals", residual())
    print("degree in t and leading coefficients (Y power, value)", deformation())
