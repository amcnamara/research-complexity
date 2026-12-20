"""Exact finite circular factors in Z[z]/(z^8+1), z a primitive 16th root.
All tables here use integer numerators. The test grid is deliberately small.
"""

from functools import cache
from itertools import product


def add(terms):
    out = [0]*8
    for z in terms:
        for i, a in enumerate(z):
            out[i] += a
    return tuple(out)


def monomial(k, a=1):
    i = k % 16
    out = [0]*8
    out[i % 8] = a if i < 8 else -a
    return tuple(out)


@cache
def mul(x, y):
    out = [0]*8
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y):
                out[(i+j) % 8] += a*b if i+j < 8 else -a*b
    return tuple(out)


@cache
def edge(n, q, x, j):
    # numerator of F_n(x/16 - j/q)/q with denominator n*q
    return add(monomial((x-16*j//q)*t, n-abs(t)) for t in range(1-n, n))


def convolution(n, q, x, y, k):
    return add(mul(edge(n, q, x, j), edge(n, q, y, (k-j) % q)) for j in range(q))


@cache
def direct(n, q, x, k):
    # denominator (n*q)^2
    return add(monomial((x-16*k//q)*t, q*(n-abs(t))**2) for t in range(1-n, n))


def check_grid():
    counts = mismatches = 0
    for n, q in [(2, 4), (3, 8), (5, 16), (8, 16), (3, 4)]:
        for x in range(16):
            assert add(edge(n, q, x, j) for j in range(q)) == monomial(0, n*q)
            for y, k in product(range(16), range(q)):
                equal = convolution(n, q, x, y, k) == direct(n, q, x+y, k)
                if q >= 2*n-1:
                    assert equal
                    counts += 1
                else:
                    mismatches += int(not equal)
    assert mismatches
    print("modes checked", counts, "failures after undersampling", mismatches)


labels = list(product(range(4), repeat=2))


def allowed(k, l):
    # zero product band, with additive floor 1/8
    return 1 + 8*int(k % 4 == 0 or l % 4 == 0)


@cache
def law(x, y):
    return add(mul(mul(direct(2, 4, x, k), direct(2, 4, y, l)),
                   monomial(0, allowed(k, l))) for k, l in labels)


@cache
def left(a, b, i, j):
    return mul(edge(2, 4, a, i), edge(2, 4, b, j))


@cache
def right(c, d, i, j):
    return add(mul(left(c, d, k, l), monomial(0, allowed(i+k, j+l))) for k, l in labels)


@cache
def reconstruct(a, b, c, d):
    return add(mul(left(a, b, i, j), right(c, d, i, j)) for i, j in labels)


def check_all_splits():
    cases = 0
    weights = set()
    for word in product((-1, 1), repeat=6):
        x, y = sum(word[:3]), sum(word[3:])
        w = law(x, y)
        weights.add(w)
        for mask in product((0, 1), repeat=6):
            t = [a*m for a, m in zip(word, mask)]
            a, b = sum(t[:3]), sum(t[3:])
            assert reconstruct(a, b, x-a, y-b) == w
            cases += 1
    assert len(weights) > 1
    print("split cells", cases, "distinct weights", len(weights))


if __name__ == "__main__":
    check_grid()
    check_all_splits()
