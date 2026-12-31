"""Deterministic small checks of (20)-(25). Uses only integer and rational arithmetic."""

from fractions import Fraction
from itertools import product
from random import Random


def pos(x):
    return max(0, x)


def close(t, v, s):
    T = pos(t)
    r = max(pos(t + v) - T, s)
    return r + pos(v - r - T) + pos(-r - (T - t))


def dual_block(t, a, b, scores):
    # A pair is (value at center after common shift, one-sided derivative).
    # Control pos(t) is shared and not included in this block's list.
    gaps = []
    zero = (0, 0)

    def hinge(center, slope):
        gaps.append(center)
        return max(zero, (center, slope))

    T = pos(t)
    lo, slope = hinge(t, b - a)
    r = (lo - T, a + slope)
    chain = [r[1]]
    for x in scores:
        h = hinge(-r[0], x - r[1])
        r = r[0] + h[0], r[1] + h[1]
        chain.append(r[1])
    u = hinge(-r[0] - T, b - r[1])
    w = hinge(-r[0] + t - T, a - r[1])
    assert r[0] == u[0] == w[0] == 0
    return chain, u[1], w[1], gaps


def local_checks():
    for t, v, s in product(range(-7, 8), repeat=3):
        assert close(t, v, s) == max(0, v, s)
    for a, b, x, y in product(range(-3, 4), repeat=4):
        for t in (-1, 0, 1):
            chain, u, w, gaps = dual_block(t, a, b, (x, y))
            p = a if t < 0 else b if t > 0 else max(a, b)
            assert chain == [p, max(p, x), max(p, x, y)]
            assert chain[-1] + u + w == max(a, b, x, y)
            assert gaps == [t, 0, 0, -pos(t), -pos(-t)]

    for r in range(2, 7):
        words = order(r)
        for j, (bit, *tail) in enumerate(words[2:], start=2):
            for field, anchor in product((-1, 1), (0, 1)):
                # Choose the base field on one bit to force this tie.
                shift = anchor * field - bit * (field + 2 * sum(tail))
                fields = [0 if z else -100 for z in tail]
                fields[tail.index(1)] = shift

                def val(word):
                    return word[0] * (field + 2 * sum(word[1:])) + sum(
                        f * z for f, z in zip(fields, word[1:])
                    )

                assert val(words[j]) == val(words[anchor])
                assert all(val(w) < val(words[j]) for w in words[2:j])
    print("3375 closing tests, 7203 directional tests and local fields through r=6 passed")


def order(r):
    return [
        (bit, *tail)
        for tail in sorted(product((0, 1), repeat=r - 1),
                           key=lambda z: (any(z), -sum(z), z))
        for bit in (0, 1)
    ]


def rank(rows):
    basis = {}
    for row in rows:
        v = list(map(Fraction, row))
        for j, a in enumerate(v):
            if not a:
                continue
            if j not in basis:
                basis[j] = [x / a for x in v]
                break
            v = [x - a * y for x, y in zip(v, basis[j])]
    return len(basis)


def sample(n, r, u):
    # Evaluate the listed basis and the mixed readings on a small price sample.
    joint, wall, mixed, leaves = [], [], [], []
    for tag in product((0, 1), repeat=n - r):
        scores = []
        for payload in order(r):
            x = tag + payload
            p = x + tuple(x[i] * x[j] for i in range(n) for j in range(i + 1, n))
            scores.append(sum(w * v for w, v in zip(u, p)))
        a, b, *rest = scores
        A, U, _, _ = dual_block(-1, a, b, rest)
        R, _, W, _ = dual_block(1, a, b, rest)
        C, _, _, _ = dual_block(0, a, b, rest)
        assert C[-1] == A[-1] + U == R[-1] + W
        joint.extend(A[1:] + R[1:] + [C[-1]])
        wall.extend(C[:-1])
        mixed.extend([2 * x - y for x, y in zip(A[1:], R[1:])] + [2 * U, -W])
        leaves.append(C[-1])
    tree = []
    while len(leaves) > 1:
        leaves = [max(x, y) for x, y in zip(leaves[::2], leaves[1::2])]
        tree.extend(leaves)
    return u + tree + joint, u + tree + joint + wall, u + tree + mixed


def sample_checks():
    rng = Random(871)
    for n, r in [(3, 3), (4, 2), (4, 3), (4, 4)]:
        D, N, B = n * (n + 1) // 2, 2**n, 2**(n - r)
        rows = [sample(n, r, [rng.randint(-60, 60) for _ in range(D)]) for _ in range(100)]
        got = [rank(table) - D for table in zip(*rows)]
        expected = [2*N - 2*B - 1, 3*N - 4*B - 1, N + B - 1]
        print(f"n={n} r={r} joint, including wall, mixed ranks modulo raw = {got}")
        assert got == expected


if __name__ == "__main__":
    local_checks()
    sample_checks()
