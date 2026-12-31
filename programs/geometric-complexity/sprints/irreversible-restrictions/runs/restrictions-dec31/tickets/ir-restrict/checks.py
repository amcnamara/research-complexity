"""Small exact tests of the pinning argument. Run with python3 -B."""
from itertools import combinations, combinations_with_replacement, product


def spins(n):
    return product((-1, 1), repeat=n)


def one_bit():
    tests = ties = 0
    # Signs and permutations absorb negative coefficients, including the
    # extra sign representing the affine constant.
    for n in range(1, 8):
        for a in combinations_with_replacement(range(1, 6), n):
            big = a[-1] >= sum(a[:-1])
            f = {x: sum(u * v for u, v in zip(a, x)) for x in spins(n)}
            # Walsh transform unnormalized. Odd levels vanish by symmetry.
            quadratic = all(
                sum(abs(f[x]) * monomial(x, S) for x in f) == 0
                for k in range(4, n + 1, 2)
                for S in combinations(range(n), k)
            )
            assert quadratic == (big or n == 3)
            if quadratic:
                for x, t in f.items():
                    z = x[-1] if big else (1 if sum(x) > 0 else -1)
                    assert z * t == abs(t)
                    ties += int(t == 0)
            tests += 1
    return tests, ties


def monomial(x, S):
    p = 1
    for j in S:
        p *= x[j]
    return p


def squarefree_power(edges, d):
    p = {0: 1}
    for _ in range(d):
        q = {}
        for e, c in edges.items():
            for m, b in p.items():
                if e & m == 0:
                    q[e | m] = q.get(e | m, 0) + c * b
        p = {m: b for m, b in q.items() if b}
    return p


def power_tests():
    # All ten signed leaf weights, with a fixed five-edge star.
    total = 0
    n = 6
    other = [2**i + 2**j for i, j in combinations(range(1, n), 2)]
    star = {1 + 2**i: 1 for i in range(1, n)}
    for v in product((-1, 0, 1), repeat=len(other)):
        rest = {e: c for e, c in zip(other, v) if c}
        assert bool(squarefree_power(star | rest, 2)) == bool(rest)
        total += 1
    # At four neighbors the linear inclusion map can have a kernel.
    # This test does not impose the other power equations.
    w = {6: 1, 24: 1, 10: -1, 20: -1}
    assert all(sum(b for m, b in w.items() if m & t == m) == 0
               for t in range(32) if t % 2 == 0 and t.bit_count() == 3)
    return total


def counts():
    tests = 0
    for k in range(1, 9):
        d = 2**k
        n = 2*d - 1
        for w in range(n + 1):
            gap = [(w - 2*y) * (w - 2*y - 1) for y in range(d)]
            assert min(gap) == 0 and gap.count(0) == 1 and gap[w//2] == 0
            tests += 1
        assert n <= 8*(d - 1) + 1
    return tests


if __name__ == "__main__":
    print("one-bit coefficient lists and ties", one_bit())
    print("full star checks", power_tests())
    print("two-layer register counts", counts())
