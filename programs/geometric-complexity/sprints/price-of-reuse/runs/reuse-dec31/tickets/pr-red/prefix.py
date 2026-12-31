"""Exact controls for the prefix construction. No optimization or LP routine."""
from itertools import combinations, product
from random import Random

from escape import coefficients, controls, crosses


def profile(n):
    upper = n.bit_length()
    width = (16 * (upper + 1) ** 2 - 1).bit_length()
    k = n - width
    d, m = 2 * (k // 6), k // 3
    r = d.bit_length()
    return width, k, d, m, r, k // (3 * r)


def protected(n):
    b, _, _, _, r, _ = profile(n)
    weights = [2 * j + 3 for j in range(r)]
    digits = [1 << j for j in range(b)]
    H = sum(digits)
    u = [sum(weights) - H] + [-w for w in weights] + digits
    assert all(0 < abs(a) < 2 * n for a in u)
    scales = (4, -4, 8 * n, -8 * n)
    # For each unprotected label the mixed scores are these digits
    # times one common power of the base.
    alphabet = [a * s for a in u for s in scales]
    assert len(set(alphabet)) == len(alphabet)
    B = 64 * n * (H + 1) + 1
    assert 2 * max(map(abs, alphabet)) < B
    # Compactly label the protected coordinates first.
    power = [B**j for j in range(len(u))]
    mult = B * sum(power)
    scores = set()
    for i, j in combinations(range(len(u)), 2):
        for s in scales:
            delta = s * (u[i] * power[j] + u[j] * power[i])
            assert 2 * abs(delta) < mult
            score = 2 * mult * s * u[i] * u[j] + delta
            assert abs(score) > mult and score not in scores
            scores.add(score)
    for mask in range(1 << r):
        number = sum(w for i, w in enumerate(weights) if mask >> i & 1)
        assert 0 <= number <= H
        z = [1] + [1 - 2 * ((mask >> i) & 1) for i in range(r)]
        z += [1 - 2 * ((number >> i) & 1) for i in range(b)]
        assert sum(a * b for a, b in zip(u, z)) == 0
    return 1 << r, len(alphabet), len(scores)


def replay(n, q):
    b, k, d, m, r, t = profile(n)
    assert 15 * q + 1 <= d and d + m + r * t <= k
    assert t > 3 and m >= 2
    rng = Random(178)
    # All-ones masks twice, then the indicated random masks.
    patterns = [(rng.getrandbits(t - 3) << 2) | 3 for _ in range(d)]
    signatures = set(patterns)
    signatures.update(a & c for a, c in combinations(patterns, 2))
    assert len(signatures) == d * (d + 1) // 2
    assert all(v.bit_count() >= 2 for v in signatures)
    masks = [{i for i, v in enumerate(patterns) if v >> h & 1} for h in range(t - 1)]
    assert masks[0] == masks[1] == set(range(d))
    words = list(product(range(q), repeat=3))
    T = 4 * len(words)**2 * 8

    def read(w, mask):
        return sum(v for (i, j), v in w.items() if i in mask and j in mask)

    def losses(count, register):
        l = count - register
        return l * (l - 1) // 2, l * (l + 1) // 2, l**2

    for y in words:
        v = {e: T * w for e, w in coefficients(q, y).items()}
        _, _, B = controls(q, y)
        # With data B the earlier registers contain counts, while
        # the empty probe has all these registers equal to zero.
        for A in masks:
            count = len(A & B)
            assert count < (1 << r)
            assert losses(count, count) == losses(0, 0) == (0, 0, 0)
            val = read(v, A)
            correction = -(val // 2)
            # The weight-one by weight-two pair has coefficients 2 and 4.
            assert val + 2 * correction == 2 * val + 4 * correction == 0
        for x in words:
            A, Y, _ = controls(q, x)
            assert read(v, Y) == 0
            assert losses(len(Y & B), 1) == losses(0, 1) == (1, 0, 1)
            val = read(v, A)
            h = len(A & B)
            assert (val == T and h == 1) if x == y else h >= 4
            shifted = [s + z - w for s, z, w in
                       zip((val, val, 2 * val), losses(h, 1), losses(0, 1))]
            assert min(shifted) >= 0
    return len(signatures), len(masks), len(masks) * len(words), crosses(q)


def products():
    # Exhaust unrestricted same-mask diagonal ratios within two-level groups.
    count = 0
    for i, j, c, d, a, b in product((0, 1), (0, 1), (1, 3), (1, 3),
                                     (1, 2, 20), (1, 2, 20)):
        M = 10
        if i == j and c != d:
            continue
        # The diagonal losses are a*c and b*d. When the profiles
        # differ, the swap lower bounds on the crosses are M*c and M*d.
        ef, fe = (b * d, a * c) if i == j else (M * c, M * d)
        assert c * b <= 2 * ef and d * a <= 2 * fe
        assert 4 * ef * fe >= (c * a) * (d * b)
        count += 1
    return count


if __name__ == "__main__":
    print("Word, mixed digit, protected slot counts", protected(2200))
    print("Profiles, prefix, corrections, crosses", replay(2200, 3))
    print("Product controls", products())
