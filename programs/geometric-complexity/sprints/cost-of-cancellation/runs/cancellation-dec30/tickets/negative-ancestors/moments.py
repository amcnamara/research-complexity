"""Extra apex direction and true-wall controls, in exact arithmetic."""
from fractions import Fraction
from itertools import combinations, product
from math import factorial, prod

from checks import dot, evaluate, moment_graph


def determinant(rows):
    a = [list(map(Fraction, row)) for row in rows]
    value = 1
    for i in range(len(a)):
        j = next((r for r in range(i, len(a)) if a[r][i]), None)
        if j is None:
            return 0
        if j != i:
            value = -value
            a[i], a[j] = a[j], a[i]
        value *= a[i][i]
        for row in a[i+1:]:
            scale = row[i] / a[i][i]
            for k in range(i, len(a)):
                row[k] -= scale*a[i][k]
    return value


def centers():
    count = 0
    for p in (1, 2, 3, 4):
        b = 3
        M = 2**b
        K = 1 + factorial(p+3)*M**((p+2)*(p+3))
        rows, outputs = moment_graph(p+1, b)
        n = len(rows)
        q, bounds = [0]*n, [0]*n
        for i in reversed(range(n)):
            limit = sum(abs(o[i+2]) for o in outputs)
            limit += sum(abs(rows[j][i+2])*bounds[j] for j in range(i+1, n))
            q[i], bounds[i] = 1+limit, 1+2*limit
        matrix = []
        for i in range(M):
            vals = evaluate(rows, (i, 1))
            powers = [dot(v, vals) for v in outputs]
            matrix.append([1, i, *powers[:-1], K*dot(q, vals[2:])+powers[-1]])
        for ids in combinations(range(M), p+3):
            det = determinant([matrix[j] for j in ids])
            reference = prod(j-i for i, j in combinations(ids, 2))
            assert 0 < reference < K and det != 0 and (det-reference) % K == 0
            count += 1
    return count


def flag_checks():
    # In the recoded displayed coordinates the fixed edge has endpoint
    # scores s and t. The base price is zero minus bit disagreements
    # on the fixed coordinates. Only prescribed extensions tie at center.
    centers = restrictions = 0
    for n in range(1, 8):
        for j in range(n):
            seen = set()
            for prefix in product((0, 1), repeat=j):
                tied = set()
                for z in product((0, 1), repeat=n):
                    base = sum((2*b-1)*v for b, v in zip(prefix, z))
                    r = sum(prefix)
                    assert base <= r
                    if base == r:
                        tied.add(z)
                assert len(tied) == 2**(n-j) and tied.isdisjoint(seen)
                seen.update(tied)
                centers += 1
                for side in (-1, 1):
                    # Lower the endpoint prices with small strict separation.
                    a, b = r-1+Fraction(side, 4), r-1-Fraction(side, 4)
                    assert a < r and b < r and (a-b)*side > 0
                    restrictions += 1
            assert len(seen) == 2**n
    return centers, restrictions


if __name__ == "__main__":
    assert __debug__
    print("integer moment minors", centers())
    print("fixed-bit centers, side tests", flag_checks())
