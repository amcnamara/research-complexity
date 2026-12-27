"""Finite Fourier check on the sixteen even rows of length five."""

from itertools import combinations


def transform(values):
    # Characters indexed by subsets of the first four positions. The last
    # coordinate character equals the sum of all four in the binary dual.
    a = list(values)
    for j in (1, 2, 4, 8):
        for i in range(16):
            if i & j:
                continue
            x, y = a[i], a[i + j]
            a[i], a[i + j] = x + y, x - y
    return a  # Numerators with denominator sixteen.


def run():
    coords = (1, 2, 4, 8, 15)
    edges = {a ^ b for a, b in combinations(coords, 2)}
    assert len(edges) == 10 and not edges.intersection(coords)
    assert set(coords) | {0} | edges == set(range(16))
    p = transform([x & 1 for x in range(16)])
    assert p[0] == 8 and p[1] == -8
    # The multiplier 2 sees the wrong row when all singletons, but no
    # pairs, are short. Erasing every position except the first fixes it.
    assert sum(p[2 ^ i] for i in (0,) + coords) == 8
    assert all(p[a] + p[a ^ 1] == 0 for a in range(16))
    assert len(set(transform([1] + [0] * 15))) == 1
    assert transform([1] + [0] * 15)[0] == 1

    # All indicators. Only position one remains unmasked. Check visibility
    # against its projection and the finite support bound in two fields.
    for mask in range(1 << 16):
        a = transform([(mask >> i) & 1 for i in range(16)])
        for prime in (0, 3):
            def nonzero(b):
                return b % prime != 0 if prime else b != 0

            if mask:
                assert mask.bit_count() * sum(map(nonzero, a)) >= 16
            for sign, keep in ((1, 0x5555), (-1, 0xAAAA)):
                visible = any(nonzero(c + sign * a[i ^ 1]) for i, c in enumerate(a))
                assert visible == bool(mask & keep)
    print("65536 indicators, two signs, rationals and GF(3). Unmasked counterexample 1/2.")


if __name__ == "__main__":
    run()
