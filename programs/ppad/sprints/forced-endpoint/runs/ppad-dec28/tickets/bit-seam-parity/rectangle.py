"""Finite checks for the Pascal rectangle, degree and odd symmetric dual."""
from math import comb


def binary_degree(X, Y):
    if min(X, Y) < 0:
        return 0
    R = 1 << (X & Y).bit_length()
    m = X + Y + 1
    return m - m % R


def mobius(m, table):
    values = table.copy()
    for i in range(m):
        bit = 1 << i
        for v in range(1 << m):
            if v & bit:
                values[v] -= values[v ^ bit]
    return values


def cubes(m):
    weights = [v.bit_count() for v in range(1 << m)]
    for X in range(m):
        J = binary_degree(X, m-1-X)
        table = [int(k > X) for k in weights]
        real = mobius(m, table)
        assert real[-1]
        assert max(k for c, k in zip(real, weights) if c % 2) == J
        dual = [(-1)**(J-k)*comb(m-k, J-k) if k <= J else 0 for k in weights]
        assert sum(a*b for a, b in zip(table, dual)) % 2 == 1
        # Pair with each monomial by adding over supersets.
        for j in range(m):
            bit = 1 << j
            for v in range(1 << m):
                if not v & bit:
                    dual[v] += dual[v | bit]
        assert dual == [int(k == J) for k in weights]


def rectangles(limit):
    # Compute J by Pascal's rule alone, keeping the maximum attained
    # on the rectangle to the lower left of the current entry.
    prev = [0]*limit
    row = [0]*limit
    strict = 0
    pairs = 0
    for X in range(limit):
        for Y in range(limit-X):
            prev[Y] = 1 if X*Y == 0 else prev[Y] ^ prev[Y-1]
            m = X+Y+1
            J = max(row[Y], row[Y-1] if Y else 0, m*prev[Y])
            row[Y] = J
            assert J == binary_degree(X, Y)
            assert comb(m, J)*comb(J-1, X) % 2 == 1
            assert int(J == m) == prev[Y]
            strict += J < m
            pairs += 1
    return pairs, strict


def seams(limit):
    tested = 0
    for n in range(1, limit+1):
        Q = 1 << (n-1).bit_length()
        for t in range(2*n):
            m = 2*n-1-t
            observed = [0]*(m+1)
            for u in range(t+1):
                X, Y = n-1-u, n-1-(t-u)
                if min(X, Y) < 0:
                    assert binary_degree(X, Y) == 0
                    continue
                expected = binary_degree(X, Y)
                for w in range(1, m+1):
                    # Every crossing interval of width w inside the profile.
                    actual = max(binary_degree(x, w-1-x)
                                 for x in range(max(0, w-1-Y), min(w-1, X)+1))
                    assert actual == min(w, expected)
                    observed[w] = max(observed[w], actual)
                    tested += 1
            assert observed == [min(Q, w) for w in range(m+1)]
    return tested


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    for width in range(1, 13):
        cubes(width)
    print("78 complete threshold cubes through 12 bits")
    print("rectangles and strict losses", rectangles(200))
    print("profile widths", seams(28))
