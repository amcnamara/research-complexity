"""Finite probability tables and layout tests only. No machine simulation."""
from fractions import Fraction as F
from itertools import combinations, product


def sign(t, i):
    return 1-2*((t & i).bit_count() % 2)


def inverse(data):
    return [sum(sign(t, i)*x for t, x in enumerate(data))/F(len(data))
            for i in range(len(data))]


def check_rows():
    n = 8
    examples = flips = 0
    for bits in product((0, 1), repeat=n):
        rows = [sum(sign(t, i)*bit for i, bit in enumerate(bits))
                for t in range(n)]
        assert inverse(rows) == list(bits)
        examples += n
        for j in range(n):
            changed = [sign(t, j)*(1-2*b) for t, b in enumerate(bits)]
            coeffs = inverse(changed)
            assert coeffs[j] == 1-F(2*sum(bits), n)
            assert max(abs(v-(i == j)) for i, v in enumerate(coeffs)) <= F(2*sum(bits), n)
            flips += 1
    diffuse = [F(sign(t, 3), n) for t in range(n)]
    assert sum(map(abs, diffuse))/n == inverse(diffuse)[3] == F(1, n)
    print("indicator coordinates, sign changes", examples, flips)


def test_sets():
    # A seed selects a subset. A separate word contributes arbitrary
    # qualifying bits. Distinct certificates for the same length count once.
    n = 5
    sets = [tuple(i for i in range(n) if mask >> i & 1) for mask in range(2**n)]
    count = 0
    for S in sets:
        for b in range(1, n+1):
            for j in range(b):
                options = list(combinations(S, b))
                for flags in sets:
                    for t in range(8):
                        for s in (-1, 1):
                            hits = [a for a in options if a[j] in flags and sign(t, a[j]) == s]
                            first = bool(hits)
                            second = any(any(r not in a for r in S) for a in hits)
                            actual = len(S) == b and S[j] in flags and sign(t, S[j]) == s
                            assert int(first)-int(second) == actual
                            count += 1
    # Unqualified overflow subtraction would create a negative mass here.
    assert int(False)-int(len((0, 1)) > 1) == -1
    print("qualified subtractions", count)


def grid_choice(local, rows):
    # Each component of the mean loss is a weighted list of (address, estimate).
    n = len(local)
    grid = [F(x, n) for x in range(n+1)]
    costs = [[sum((w*abs(x-y) for w, i, y in rows if i == r), F(0))
              for x in grid] for r in range(n)]

    def score(v):
        return max(local[i][x] for i, x in enumerate(v)) + sum(
            costs[i][x] for i, x in enumerate(v))

    best = None
    for cutoff in sorted(set(x for row in local for x in row)):
        feasible = [[j for j, loss in enumerate(row) if loss <= cutoff] for row in local]
        if all(feasible):
            v = [min(js, key=costs[i].__getitem__) for i, js in enumerate(feasible)]
            best = min(best, score(v)) if best is not None else score(v)
    return best, min(score(v) for v in product(range(n+1), repeat=n))


def check_fitting():
    n = 3
    cases = 0
    for mass in product((0, 1, 3), repeat=n):
        for pattern in product((0, 1), repeat=n):
            local = [[F(m*abs(j-n*y), n*n) for j in range(n+1)]
                     for m, y in zip(mass, pattern)]
            rows = [(F(1, 2*n), r, 1-y) for r, y in enumerate(pattern)]
            rows += [(F(1, 2*n), 0, y) for y in pattern]
            fast, full = grid_choice(local, rows)
            assert full == fast
            cases += 1
    print("grid optima vs full products", cases)


def times():
    count = 0
    for d in range(17):
        n = 2**d
        for t in {0, n//2, n-1}:
            r, m = n+t, 8*n+t
            assert 16 * (1 << r.bit_length()) == 32*n
            assert 16 * (1 << m.bit_length()) == 256*n
            for k in (1, 9, 128, 1025):
                for duration in (0, k*(m+1), k*16*n-1, k*16*n, k*16*n+1):
                    u = (duration+k-1)//k
                    bill = 8*(m+1) + 8*min(m+1, u) + 16*max(0, u-m-1)
                    assert (bill <= 256*n) == (duration <= k*16*n)
                    count += 1
    print("grouped deadlines", count)


def padding():
    # The identity and a second direct layout copying each power of two
    # on a burst of floor(sqrt(N)) consecutive lengths.
    from math import isqrt
    total = 0
    for d in range(1, 101):
        n = 2**d
        size = isqrt(n)
        assert n+size <= 2*n
        total += size
        assert total <= 4*size
        assert F(total, n) <= F(4, size)
        for m in {n, n+size-1, n+size, 2*n-1}:
            target = n if m < n+size else m
            assert (target.bit_count() == 1) == (m < n+size)
            assert m.bit_count() != 1 or m < n+size
    print("sparse bursts", 100, "last burst", size)


if __name__ == "__main__":
    check_rows()
    test_sets()
    check_fitting()
    times()
    padding()
