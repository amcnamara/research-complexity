"""Verify the empty coefficient identity on complete slices over the integers."""
from itertools import combinations
from math import comb


def subsets(N, s):
    for X in combinations(range(N), s):
        yield sum(1 << i for i in X)


def empty_coefficient(N, s):
    """Transpose of the slice basis with an appended empty-set unit column."""
    X = list(subsets(N, s))
    matrix = []
    for size in range(s+1):
        for J in combinations(range(1, N+1), size):
            if all(j >= 2*i for i, j in enumerate(J, 1)):
                mask = sum(1 << (j-1) for j in J)
                matrix.append([int(x & mask == mask) for x in X]+[int(size == 0)])
    n = len(X)
    assert len(matrix) == n
    # Fraction-free elimination, including the augmented column.
    previous = 1
    for i in range(n):
        j = next(j for j in range(i, n) if matrix[j][i])
        matrix[i], matrix[j] = matrix[j], matrix[i]
        row = matrix[i]
        pivot = row[i]
        for lower in matrix[i+1:]:
            v = lower[i]
            for j in range(i+1, n+1):
                a = pivot*lower[j]-v*row[j]
                assert a % previous == 0
                lower[j] = a//previous
            lower[i] = 0
        previous = pivot
    assert abs(previous) == 1
    vals = [0]*n
    for i in reversed(range(n)):
        row = matrix[i]
        a = row[-1]-sum(row[j]*vals[j] for j in range(i+1, n))
        assert a % row[i] == 0
        vals[i] = a//row[i]
    return dict(zip(X, vals, strict=True))


def verify(N):
    c = {}
    for s in range(N//2+1):
        weights = empty_coefficient(N, s)
        assert sum(weights.values()) == 1
        for J in range(1 << N):
            a = J.bit_count()
            actual = sum(v for x, v in weights.items() if x & J == J)
            if a == s:
                c[J] = actual
            assert actual == c.get(J, 0)*comb(s, a)
    return (N//2+1)*(1 << N)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    print(sum(verify(N) for N in range(1, 11)), 'slice-monomial identities')
