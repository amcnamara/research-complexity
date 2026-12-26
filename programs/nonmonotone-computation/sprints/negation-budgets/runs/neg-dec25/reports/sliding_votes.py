"""Finite checks of clipped votes and cyclic averaging, not a construction of a band simulator."""

from itertools import product


def words(n):
    return product((0, 1), repeat=n)


def windows():
    checks = 0
    for n in range(1, 5):
        domain = list(words(n))
        pairs = [(i, i | (1 << j)) for i in range(1 << n) for j in range(n)]
        for f in words(len(domain)):
            if any(f[i] > f[j] for i, j in pairs):
                continue
            for d in range(1, n + 2):
                votes = []
                for top in range(n + d):
                    values = [int(sum(x) > top or (sum(x) + d > top and y))
                              for x, y in zip(domain, f)]
                    assert all(values[i] <= values[j] for i, j in pairs)
                    votes.append(values)
                for i, (x, y) in enumerate(zip(domain, f)):
                    ones = sum(row[i] for row in votes) + n - sum(x)
                    assert 2 * ones - (2*n+d) == d * (2*y - 1)
                    checks += 1
    return checks


def shift(x, a):
    n = len(x)
    for j in range((n-1).bit_length()):
        step = (1 << j) % n
        bit = (a >> j) & 1
        x = tuple(((1-bit) & x[i]) | (bit & x[(i+step) % n]) for i in range(n))
    return x


def rotation():
    tests = 0
    for n in range(2, 9):
        for x in words(n):
            images = [x[n-a:] + x[:n-a] for a in range(n)]
            assert all(shift(y, a) == x for a, y in enumerate(images))
            totals = [sum(bits) for bits in zip(*images)]
            for t in words(n):
                assert sum(a*b for a, b in zip(totals, t)) == sum(t) * sum(x)
                tests += 1
    return tests


def controlled():
    # The raw word shifts but the guard on the second routed wire does not.
    for n in range(2, 10):
        for a in range(n):
            scores = []
            for j in (0, 1):
                x = tuple(int(i == j) for i in range(n))
                f, g = shift(x[n-a:] + x[:n-a], a)[:2]
                out = (f & g) | ((f | g) & (1-g))
                assert out == f == 1-j
                scores.append(g + out)
            assert scores == [1, 1]


if __name__ == "__main__":
    print("window inputs", windows())
    print("mask and input pairs", rotation())
    controlled()
    print("internal guard control passed")
