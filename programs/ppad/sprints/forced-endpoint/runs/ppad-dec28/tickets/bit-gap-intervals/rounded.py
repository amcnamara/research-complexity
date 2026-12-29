"""Inclusive caps and tests for the restricted winding orders."""
from itertools import product
from cover import evaluate


def inclusive(N, h):
    count = 0
    for k in range(1, N*h+1):
        for A, F in product(range(k+1), range(k)):
            E, B = k-A, k-1-F
            D = A-F
            if 3*abs(2*D-1) < 2*k-1:
                continue
            assert B+F == k-1
            assert evaluate(N, B, F, D, h) == int(D > 0)
            count += 1
    return count


def examples(q, h):
    m = q//h
    # Each row gives B/h, F/h, two D values and the first rounded W.
    # Here B counts left negatives, F counts right negatives, W=D-1+4q.
    pairs = [
        (0, 3*m-1, h-3*q, 1-q, m),
        (m-1, m, -q, q-h+1, 3*m-1),
        (m, m-1, h-q, q+1, 3*m),
        (2*m-1, m, -q, q, 3*m-1),
    ]
    for b, f, first, second, z in pairs:
        for i, D in enumerate((first, second)):
            B, F = b*h, f*h
            k = B+F+1
            A, E = D+F, k-D-F
            assert 1 <= k <= 3*q-h+1
            assert min(A, E, B) >= 0 and F >= 1
            assert A+B == D+k-1 and A+E == k
            assert 3*abs(2*D-1) >= 2*k-1
            W = D-1+4*q
            assert W//h == z+i*2*m
            yield B, F, W, int(D > 0)


def moments(q, h):
    S = list(examples(q, h))
    assert len(set(S)) == 8 and sum(row[3] for row in S) == 3
    bound = 3*q+h
    # Use row masks of all raw negative-count binomial orders. Only W
    # has to be rounded. Parities here use the digit identity.
    X, Y, Z = [[sum(1 << i for i, row in enumerate(S) if row[axis] & j == j)
                for j in range(bound+1)] for axis in range(3)]
    count = 0
    for l in range(0, bound, h):
        for i in range(bound-l):
            for j in range(bound-l-i):
                s = (X[i] & Y[j] & Z[l]).bit_count() % 2
                assert s == 0
                count += 1
    return count


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for N in (5, 6):
        print('N', N, sum(inclusive(N, h) for h in (1, 2, 4, 8, 16)),
              'profiles with endpoint included')
    tests = [moments(1 << j, 1 << i) for j in range(2, 7) for i in range(1, j)]
    print(len(tests), 'eight-row families,', sum(tests), 'restricted moments')
