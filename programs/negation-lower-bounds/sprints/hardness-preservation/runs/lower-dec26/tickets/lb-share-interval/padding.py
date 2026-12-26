"""Independent small profile and minor checks for (45)-(46)."""
from itertools import combinations, product
from math import comb, factorial, perm


def coeff(p, x):
    return comb(p, x) if 0 <= x <= p else 0


def det(matrix):
    if not matrix:
        return 1
    head, *tail = matrix
    return sum((-1)**j * t * det([row[:j] + row[j+1:] for row in tail])
               for j, t in enumerate(head))


def check():
    profiles = coefficients = minors = pairs = 0
    for p in range(10):
        for d in range(6):
            xs = range(d, p+1)
            for size in range(1, min(d+1, len(xs)) + 1):
                for starts in combinations(range(d+1), size):
                    for ends in combinations(xs, size):
                        assert det([[coeff(p, x-j) for j in starts] for x in ends]) > 0
                        minors += 1
            vectors = []
            for c in product((-1, 0, 1), repeat=d+1):
                if not any(c):
                    continue
                zeros = set()
                for x in range(p+d+1):
                    value = sum(y * coeff(p, x-j) for j, y in enumerate(c))
                    poly = sum(y * perm(x, j) * perm(p+d-x, d-j)
                               for j, y in enumerate(c))
                    assert factorial(x)*factorial(p+d-x)*value == factorial(p)*poly
                    coefficients += 1
                    if value == 0:
                        zeros.add(x)
                assert len(zeros) <= d
                nz = [y for y in c if y]
                changes = sum(i != j for i, j in zip(nz, nz[1:]))
                upper = zeros.intersection(xs)
                assert len(upper) <= changes
                if d <= 4 and p >= d:
                    vectors.append((c, upper))
                profiles += 1
            for (a, x), (b, y) in combinations(vectors, 2):
                # Distinct nonzero ternary columns are dependent iff opposite.
                rank = 1 if all(u == -v for u, v in zip(a, b)) else 2
                support = sum(bool(u or v) for u, v in zip(a, b))
                assert len(x & y) <= support - rank
                pairs += 1
    return profiles, coefficients, minors, pairs


if __name__ == "__main__":
    print("profiles, coefficients, positive minors, column pairs", *check())
