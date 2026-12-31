"""Check the guard calculation and two sparse alternatives, using integers."""

from itertools import product, permutations, combinations


def anchors():
    count = 0
    for b in (8, 16, 32):
        for z0, sign1, sign2 in product(range(-2 * b, 2 * b + 1), (-1, 1), (-1, 1)):
            top = [sign1 * b, sign2 * (b // 2)]
            chosen = max(top, key=lambda a: abs(2 * z0 + a))
            for a, y0 in product(top, range(2)):
                # Twice the singleton reading at a constant reference bit vector.
                w = a * (2 * z0 + a + 1 - 2 * y0)
                assert 0 < abs(w) <= 6 * b * b
                if a == chosen:
                    assert 16 * abs(w) >= b * b
                for coeff in (-1, 0, 1):
                    # Test both signs at delta/2, delta, 2 delta in units 1/(64 B).
                    shifted = [128 * b * coeff * a + j * w for j in (-4, -2, -1, 1, 2, 4)]
                    assert all(shifted)
                    if coeff:
                        assert all(v * coeff * a > 0 for v in shifted)
                    else:
                        assert shifted[0] * shifted[-1] < 0
                    count += 1
    print(count, "signed singleton and first-step checks")


def guards():
    count = 0
    for p, w in product(range(-180, 181), repeat=2):
        # p is the pair score in units of the smallest shift.
        if w == 0:
            continue
        if p > 2 * abs(w) or p < -2 * abs(w):
            assert min(abs(p - w), abs(p + w)) >= abs(w)
        elif 2 * abs(p) < abs(w):
            assert 2 * min(abs(p - w), abs(p + w)) >= abs(w)
        else:
            continue
        count += 1
    print(count, "inside or outside the two flanks")


def spare():
    # Pin x_s = 0 by price x_s*(1 + sum 2^j x_j).
    # A dense perturbation has nonzero s-coefficient.
    count = 0
    for s in range(7):
        for k, i in permutations(range(7), 2):
            for signs in product((-1, 1), repeat=7):
                def pin(u, v):
                    if u == s:
                        return 2**v
                    if v == s:
                        return 2**u
                    return 0

                # Dense shifts with k or i equal to s are checked as well.
                shift = sum(signs[j] * pin(k, j) for j in range(7) if j != k)
                assert abs(shift) < 256
                assert all(256 * pin(k, i) + sign * shift != 0 for sign in (-1, 1))
                if s not in (k, i):
                    assert pin(k, i) == 0
                count += 1
    print(count, "dense perturbations exposed by the pin")


def sparse():
    count = 0
    for x, y, z, d in product((-1, 1), repeat=4):
        # Read E_ki at a present or absent data bit, against E_kl for another
        # register bit of weight two. The unscaled first register bit k has weight one.
        present, absent = x * y, 0
        pivot = 2 * x * z
        # Choose the direction which opposes the present sign on the absent side.
        choices = [(4 * present + s * pivot, 4 * absent + s * pivot) for s in (-d, d)]
        assert any(a * b < 0 and min(abs(a), abs(b)) >= 2 for a, b in choices)
        count += 1
    print(count, "two-register comparisons")
    perms = list(permutations(range(1, 5)))
    pairs = list(combinations(range(4), 2))
    for costs in product(range(-2, 3), repeat=4):
        lo = min(sum(a * b for a, b in zip(costs, p)) for p in perms)
        assert lo == sum(costs) + sum(min(costs[i], costs[j]) for i, j in pairs)
    print(5**4, "permutahedron support identities")


if __name__ == "__main__":
    anchors()
    guards()
    spare()
    sparse()
