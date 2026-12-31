"""Check (9) on all coefficient units of a small fixed rational tensor power.

Only coefficient identities are tested. The seven terms are Strassen's
order-two identity, with a harmless transfer of a factor of 3 on each term.
This particular identity does not meet the exponent premise in (8).
"""
from itertools import product


# Coefficients indexed by (j,i) on the transposed data factor, (i,t)
# on the digit factor and (c,t) on the output. All orders are row-major.
TERMS = (
    ((1, 0, 0, 1), (1, 0, 0, 1), (1, 0, 0, 1)),
    ((0, 0, 1, 1), (1, 0, 0, 0), (0, 0, 1, -1)),
    ((1, 0, 0, 0), (0, 1, 0, -1), (0, 1, 0, 1)),
    ((0, 0, 0, 1), (-1, 0, 1, 0), (1, 0, 1, 0)),
    ((1, 1, 0, 0), (0, 0, 0, 1), (-1, 1, 0, 0)),
    ((-1, 0, 1, 0), (1, 1, 0, 0), (0, 0, 0, 1)),
    ((0, 1, 0, -1), (0, 0, 1, 1), (1, 0, 0, 0)),
)


def check(K):
    # H = 4. Each term transfers a factor 3 to the digit leg. In the
    # tensor square h_l is integral with norm at most 6^2, D_l has
    # denominator 9. Clear that denominator on both sides of (9).
    def tensor(u, v):
        return [[u[2*(i//2) + j//2] * v[2*(i%2) + j%2]
                 for j in range(4)] for i in range(4)]

    paths = []
    for (d1, x1, v1), (d2, x2, v2) in product(TERMS, repeat=2):
        D = tensor(d1, d2)
        X = tensor(x1, x2)
        assert 9 * sum(abs(z) for row in X for z in row) <= 36
        output = [sum(u*K**i for i, u in enumerate(row)) for row in tensor(v1, v2)]
        paths.append((D, X, output))

    place = 1
    digits = 1
    while place < 36:
        place *= K
        digits += 1

    def unpack(y):
        assert abs(y) < 36*K
        return sum(K**i * (max(y, 0)//K**i % K - max(-y, 0)//K**i % K)
                   for i in range(digits))

    for y in range(-36*K+1, 36*K):
        assert unpack(y) == y
    count = wrong = 0
    for i, j, c, r, t in product(range(4), repeat=5):
        # A digit unit at (r,t) with the maximal digit K-1.
        factors = [(D[j][i]*v[c], unpack(9*(K-1)*x[r][t])) for D, x, v in paths]
        target = 9*(K-1)*K**t*int(i == r and j == c)
        assert sum(a*b for a, b in factors) == target
        wrong += sum(a*abs(b) for a, b in factors) != target
        count += 1
    assert wrong
    return K, len(paths), digits, count, wrong


if __name__ == "__main__":
    for alphabet in (2, 4, 16):
        print("alphabet, paths, digits per part, coefficients, sign errors", check(alphabet))
