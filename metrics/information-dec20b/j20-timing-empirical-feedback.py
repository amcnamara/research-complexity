"""Exact subset and adaptive interval checks for empirical feedback."""
from itertools import combinations, combinations_with_replacement
from fractions import Fraction as Q


def bridges():
    samples = 0
    for n in range(2, 14):
        for r in range(1, n+1):
            total = 0
            count = 0
            for group in combinations(range(n), r):
                h = 0
                dev = [0]
                for k in range(n):
                    if k+1 < n:
                        new = h + Q(r-h, n-k)
                        assert (new-Q(r*(k+1), n))/(n-k-1) == Q(n*h-r*k, n*(n-k))
                    h += k in group
                    dev.append(n*h-r*(k+1))
                assert dev[-1] == 0
                delta = max(dev)-min(dev)
                total += delta
                count += 1
                samples += 1
            assert total**2 <= 256*n*n*r*count**2
    return samples


def adaptive():
    tests = bias = 0
    for data in combinations_with_replacement(range(4), 8):
        for pilot in combinations(range(8), 4):
            # Choose the most overrepresented interval in the pilot.
            def diff(i, j, group):
                return sum((2*(k in group)-1) for k, x in enumerate(data) if i <= x <= j)
            _, a, b = max((diff(i, j, pilot), i, j) for i in range(4) for j in range(i, 4))
            after = set(range(8))-set(pilot)
            err = diff(a, b, after)
            assert err == -diff(a, b, pilot)
            bias += err < 0
            prefix = [diff(0, j, after) for j in range(-1, 4)]
            assert abs(err) <= max(prefix)-min(prefix)
            tests += 1
    assert bias
    return tests, bias


def endpoints():
    tests = 0
    for data in combinations_with_replacement(range(1, 6), 6):
        def cdf(j):
            return Q(sum(x <= j for x in data), 6)
        output = next(j for j in range(1, 6) if cdf(j) >= Q(1, 2))
        assert cdf(output-1) < Q(55, 100) and cdf(output) > Q(45, 100)
        shifted = lambda cut: cdf(cut-1)
        assert shifted(output) < Q(55, 100) and shifted(output+1) > Q(45, 100)
        tests += 1
    return tests


if __name__ == "__main__":
    print("bridges", bridges())
    print("adaptive cases, strict downward bias", adaptive())
    print("padded endpoint cases", endpoints())
