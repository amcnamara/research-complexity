"""Check the claimed parity tests and the extensions on specified levels only."""
from math import comb
from itertools import product


def C(n, i):
    return comb(n, i) if n >= 0 else (-1)**i*comb(i-1-n, i)


def fixed(q, A, B):
    if q == 2:
        return (C(A, 4)+C(A, 2)*(C(B, 2)+C(B, 4))) % 2
    h = q//2
    return (C(A, 3*h)+C(A, 4*h)+(C(A, h)+C(A, 2*h))*(C(B, 2*h)+C(B, 4*h))) % 2


def top(q, A, B):
    return sum(C(A, i)*C(B, 2*q-i) for i in range(q+1)) % 2


def rows(q, k, extension):
    count = 0
    for A, B in product(range(k+1), range(k)):
        D = A+B+1-k
        if 3*abs(2*D-1) >= 2*k-1:
            assert extension(q, A, B) == int(D > 0)
            count += 1
    return count


def cube(q):
    m = 4*q
    radius = (m+1)//3
    weights = [(-1)**w*C(w-radius-1, 2*q) for w in range(m+1)]
    for w in range(radius+1, m-radius+1):
        assert weights[w] == 0
    # Dot product against each order of monomial on all residual votes.
    for j in range(2*q):
        assert sum(C(m-j, w-j)*weights[w] for w in range(j, m+1)) == 0
    assert sum(C(m, w)*weights[w] for w in range(m+1-radius, m+1)) % 2 == 1
    # Counts in the chosen and discarded positions.
    for b, other in product(range(2*radius+1), range(m-2*radius+1)):
        w = b+other
        if w <= radius or w >= m+1-radius:
            assert (1+C(b-radius-1, 2*q)) % 2 == int(w > radius)


def parity(q, m):
    if m == 2:
        low = [(0, 0), (1, 0), (0, 1)]
        high = [(1, 2), (2, 1), (2, 2)]
    else:
        low = [(1, 0), (0, 1), (2, 0), (0, 2), (1, 1)]
        high = [(3, 2), (2, 3), (3, 3)]
    for target, pairs in enumerate((low, high)):
        for x, y in pairs:
            D = (x+y-m)*q
            assert -2*q <= D <= m*q
            assert 3*abs(2*D-1) >= 2*m*q+1 and int(D > 0) == target
    tested = 0
    for i in range((m+1)*q):
        for j in range((m+1)*q-i):
            assert sum(C(x*q, i)*C(y*q, j) for x, y in low+high) % 2 == 0
            tested += 1
    return tested


def variable(n, t):
    # Group assignments by special bit and number of occupied optional pairs.
    for size in range(1, n+1-t):
        alternating = 0
        special = 1-t
        for b in range(special+1):
            for p in range(size-special+1):
                D, k = b+p, 1+p
                assert k <= n and 3*abs(2*D-1) >= 2*k-1
                alternating += (-1)**(size-D)*C(size-special, p)*int(D > 0)
        assert alternating == (-1)**(size+1)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    evaluations = tests = 0
    for q in (1, 2, 4, 8, 16, 32, 64):
        evaluations += rows(q, 3*q, top)
        tests += parity(q, 3)
        if q > 1:
            evaluations += rows(q, 2*q+1, fixed)
            tests += parity(q, 2)
            cube(q)
    print(evaluations, 'fixed-population evaluations,', tests, 'parity moments')
    for t in (0, 1):
        variable(128, t)
    print('6 integer tests and 255 variable-population OR cubes')
