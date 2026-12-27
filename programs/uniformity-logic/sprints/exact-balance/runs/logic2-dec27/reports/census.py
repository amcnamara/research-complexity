"""Finite arithmetic for the supervisor's conditional census comparisons.

Only syntax and abstract sets are used. The answer bits below are fixtures.
"""
from itertools import combinations, product


def field(x):
    return '1' * len(x) + '0' + x


def parse_tail(y):
    r = len(y) - len(y.lstrip('1'))
    return 2*r + 1 <= len(y) and '0' not in y[2*r+1:]


def area(left, right, horizon):
    """Integrate the absolute difference of two integer step functions."""
    jumps = {}
    for sign, points in ((1, left), (-1, right)):
        for x in points:
            jumps[x] = jumps.get(x, 0) + sign
    total = last = value = 0
    for x in sorted(t for t in jumps if t < horizon):
        total += abs(value) * (x - last)
        value += jumps[x]
        last = x
    return total + abs(value) * (horizon - last)


def bins():
    # Include both actual headers (no rows) and small abstract field labels.
    headers = ['101011100', '1101011100']
    headers += [format(i, f'0{k}b') for k in range(1, 4) for i in range(2**k-1)]
    tested = events = cuts = 0
    for e, m, (c, d) in product(headers, range(2, 12), [(1, 1), (3, 2), (2, 4)]):
        ell = len(field(e)) + m
        J, D = 2**ell, 2**m
        A = int('1'+field(e)+'0'*m, 2)
        assert J <= A and A + 2*D <= 2*J
        p = 2*d
        G = J**(p-1)
        Q = D*G//4
        L = 4*c*(8+4**d)*(2+d*4**(d-1))

        def size(j):
            return 2*c*(2*j+4+(j+2)**d)**2

        valid = [u for u in range(D) if parse_tail(format(u, f'0{m}b'))]
        assert min(valid) >= D//4
        assert len(valid) == sum(2**r for r in range((m-1)//2+1))
        for a in (A, A + D):
            assert size(a) + Q <= size(a + D//4) < size(a + D)
        for u in valid:
            r = m - len(format(u, f'0{m}b').lstrip('1'))
            assert 2**r*(D-u) <= D
            assert 2**r*(size(A+D)-size(A+u)) <= L*G*D
        events += len(valid)
        # The next bin is allowed all legal positives. Negative, mixed and
        # positive rows in the first bin need not agree across deadlines.
        for row in ([], valid[1::3], valid):
            points = [size(A+u) for u in row] + [size(A+D+u) for u in valid]
            for i in {0, 1, Q//2, Q-1}:
                assert sum(size(A)+i < x <= size(A+D)+i for x in points) == len(row)
                cuts += 1
            before = [size(A+u) for u in row]
            after = [size(A+D)] * len(row)
            for X in (size(A), size(A+D//2)+1, size(A+D), 2*size(2*J)):
                loss = area(before, after, X)
                assert loss == sum(min(y, X)-min(x, X) for x, y in zip(before, after))
                assert loss <= (ell+1)*L*G*D
            tested += 1
    return tested, events, cuts


def paths():
    # OR of each rank/bit over j-tuples is the truth vector's bit query.
    # A smaller j may create a non-path by taking bits from different tuples.
    universe = range(4)
    guesses = 0
    for mask in range(16):
        true = [u for u in universe if (mask >> u) & 1]
        accepted = [0]
        for j in range(1, 5):
            tuples = list(combinations(true, j))
            row = tuple(sum(b for b in (1, 2) if any(t[i] & b for t in tuples))
                        for i in range(j))
            if j == len(true):
                assert row == tuple(true)
            if mask == 6 and j == 1:
                assert row == (3,) and 3 not in true

            def verifies(seq):
                return all(x in true for x in seq) and all(x < y for x, y in zip(seq, seq[1:]))

            if verifies(row):
                accepted.append(j)
            for fake in product(universe, repeat=j):
                assert not verifies(fake) or j <= len(true)
                guesses += 1
        assert max(accepted) == len(true)
    return guesses


if __name__ == '__main__':
    print('bin patterns, field events, window differences', *bins())
    print('false candidate rows checked over 16 truth sets', paths())
