"""Exact finite controls for adaptive selection and restricted second moments."""

from fractions import Fraction as Q
from itertools import product


def adaptive():
    # Three labels. With two bits in each bank there are eight choices.
    # The numbers of successful choices are |U| + |V|, both empty or both nonempty.
    checked = 0
    for sizes in product((0, 2, 3, 4, 5, 6, 7, 8), repeat=3):
        counts = [1]
        for s in sizes:
            counts = [(8 - s) * a + s * b
                      for a, b in zip(counts + [0], [0] + counts)]
        total = 8**3
        mu = Q(sum(sizes), 8)
        assert sum(counts) == total
        assert sum(h * c for h, c in enumerate(counts)) == mu * total
        for r in range(5):
            # Selecting every eligible test maximizes this feature's charge.
            bound = sum(h * c for h, c in enumerate(counts) if h <= r + 1)
            assert mu * sum(counts[:r + 1]) <= bound <= (r + 1) * total
            checked += 1
    print(checked, "hit laws with caps")


def sign_caps():
    m = 10
    cube = list(product((-1, 1), repeat=m))
    stats = []
    for cutoff in range(2, m + 1, 2):
        cap = [x for x in cube if sum(x) >= cutoff]
        alpha = Q(len(cap), len(cube))
        # All off-diagonal entries equal rho by permutation symmetry.
        rho = Q(sum(x[0] * x[1] for x in cap), len(cube))
        assert rho >= 0
        top = alpha + (m - 1) * rho
        k = (2 * len(cube) // len(cap)).bit_length() - 1
        assert top <= 4 * alpha * k * Q(2, 3)  # ln(2) > 2/3
        # Scalar input g(x) = 1_cap(x) sum(x).
        moment = [Q(sum(x[i] * sum(x) for x in cap), len(cube)) for i in range(m)]
        second = Q(sum(sum(x)**2 for x in cap), len(cube))
        assert second > 0
        stats.append((top, moment, second))
    for (a, u, s), (b, v, t) in product(stats, repeat=2):
        # f(x,y) = g_left(x) g_right(y). Its mixed moment factors.
        assert sum((x * y)**2 for x in u for y in v) == a * b * s * t
    print(len(stats)**2, "pairs of biased sign caps attain the covariance bound")


def parity():
    # Check both choices of the triple product sign, then take independent blocks.
    for sign in (-1, 1):
        triple = [x for x in product((-1, 1), repeat=3) if x[0] * x[1] * x[2] == sign]
        assert len(triple) == 4
        assert all(sum(col) == 0 for col in zip(*triple))
        for a, b in product(range(3), repeat=2):
            assert sum(x[a] * x[b] for x in triple) == 4 * (a == b)
    for m in (128, 129, 255, 256, 257):
        k = (2 * m - 1).bit_length()
        assert 3 * k <= m
        alpha = Q(1, 2**k)
        assert (1 - alpha)**m >= Q(1, 2)
        coefficient = 1 / (4 * alpha**2)
        assert coefficient * alpha**2 == Q(1, 4)
        optimum = coefficient * alpha
        assert Q(m, 2) <= optimum < m
        print(f"m={m}, k={k}, finite minimum={optimum}")


if __name__ == "__main__":
    adaptive()
    sign_caps()
    parity()
