"""Exact finite checks of the common restriction and three error sets."""

from itertools import combinations, product
from math import comb, isqrt


def sets(M, n):
    return [sum(1 << x for x in row) for row in combinations(range(M), n)]


def bound(t, j):
    return sum(comb(t, i) for i in range((t - j + 1) // 2))


def leaves():
    """One adaptive inspection. Lower coordinates may be tested in either order."""
    def visit(U, V):
        depth = (U | V).bit_count()
        if depth == 4:
            yield U, V
            return
        start = ((U * 5) ^ (V * 13) ^ depth) % 11
        while (U | V) & (1 << start):
            start = (start + 1) % 11
        b = 1 << start
        yield from visit(U | b, V)
        yield from visit(U, V | b)

    return tuple(visit(0, 0))


def restriction_test():
    M, n = 11, 5
    domain = sets(M, n)
    cases = 0
    # Conditional hit probability <= nq/(M-n); use actual length of V,
    # including cases where this particular inequality is vacuous.
    for code in product((0, 1, 2), repeat=M):
        U = sum(1 << i for i, x in enumerate(code) if x == 1)
        V = sum(1 << i for i, x in enumerate(code) if x == 2)
        k, v = U.bit_count(), V.bit_count()
        if k > n or k + v > 5:
            continue
        fires = sum(A & U == U and not A & V for A in domain)
        spoiled = sum(A & U == U and bool(A & V) for A in domain)
        assert fires + spoiled == comb(M - k, n - k)
        assert spoiled * (M - n) <= n * v * (fires + spoiled)
        cases += 1

    # Multiple signed leaves in a pair of scores, with overlap and cancellation.
    tree = leaves()
    boards = [[(1, tree[0]), (-1, tree[1])], [(1, tree[0]), (-1, tree[3])]]
    good = inputs = 0
    for A in domain:
        if A & (1 << 10):  # a decoder probe on the empty path
            continue
        if any(A & U == U and A & V for board in boards for _, (U, V) in board):
            continue
        good += 1
        X = A
        while True:
            inputs += 1
            for board in boards:
                active = [(s, U) for s, (U, V) in board if A & U == U and not A & V]
                full = [(s, U) for s, (U, V) in board if X & U == U and not X & V]
                assert [(s, U) for s, U in active if X & U == U] == full
            if not X:
                break
            X = (X - 1) & A
    assert 0 < good < len(domain)
    return cases, good, inputs


def table_test(t):
    full = (1 << (1 << t)) - 1
    odd = sum(1 << x for x in range(1 << t) if x.bit_count() % 2)
    labelings = 0
    for a, b in product(range(full + 1), repeat=2):
        buckets = (full ^ (a | b), b & ~a, a & ~b, a & b)
        for table in range(16):
            val = sum(bits for i, bits in enumerate(buckets) if table & (1 << i))
            if val != odd:
                continue
            labelings += 1
            if table.bit_count() == 2:
                assert odd in (a, full ^ a, b, full ^ b, a ^ b, full ^ a ^ b)
                continue
            flip = table.bit_count() == 3
            special = (15 ^ table if flip else table).bit_length() - 1
            target = (full ^ odd) if flip else odd
            f, g = a if special & 2 else full ^ a, b if special & 1 else full ^ b
            assert f & g == target
            err = [target ^ p for p in (f, g, full ^ f ^ g)]
            assert (err[0] | err[1] | err[2]) == full ^ target
            assert sum(x.bit_count() for x in err) == 1 << (t - 1)
    return labelings


def numerical_test():
    for t in range(4, 1025):
        j = isqrt(t) // 2 - 1
        assert 2 * j < t and 2 * bound(t, j) + bound(t, 2 * j) > 1 << (t - 1)
        assert comb(t, t // 2)**2 * (t + 1) <= 4**t
        for n in range(4 * t, 4 * t + 4):
            assert comb(n, j + 1) >= 4**(j + 1) * comb(t, j + 1)


if __name__ == "__main__":
    print("transcripts, common tops and subinputs", restriction_test())
    print("exact labelings", [table_test(t) for t in (1, 2, 3)])
    numerical_test()
    print("finite inequalities through n = 4099")
