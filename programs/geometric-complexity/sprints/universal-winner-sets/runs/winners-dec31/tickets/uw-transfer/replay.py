"""Exact checks of fixed examples and arithmetic from TRANSFER sections 1–4."""
from fractions import Fraction
from itertools import product


def check_two_bits():
    # Published coordinates have the low bit first. Prefix 0 has words 0, 2.
    primes = (2, 3, 5, 7, 11)
    dimension = 3 + 3 * sum(primes)
    radius = Fraction(1, 8 * dimension)
    assert dimension == 87 and radius == Fraction(1, 696)
    assert {0 % 3, 2 % 3} == {0, 2}  # the residue 1 is unused
    assert 1 - radius > radius  # tag bound versus prefix bound, also after scaling
    assert 1 - 5 * radius > 0 and -2 + 6 * radius < 0
    # The four actual scores at price -1 on the first single only.
    scores = tuple(-(word & 1) for word in range(4))
    assert scores == (0, -1, 0, -1)
    assert scores.count(0) == 2
    # Literal §3 at this one price. T=1 and every tag price is zero.
    assert min(1, max(0, 2 * 1 + 4 * 0)) == 1
    # All candidate bits and all bucket membership tests there are true.
    assert max(-1, min(1, -1)) == scores[3] == -1 < scores[0]
    print("n=2, D=87, radius=1/696, winners 0 and 2, literal score -1 vs 0")


def check_lengths():
    # Include all jumps at powers of two inside the finite window.
    retained = [n - (n.bit_length() - 1) for n in range(2, 8193)]
    assert retained[0] == 1
    assert all(b - a in (0, 1) for a, b in zip(retained, retained[1:]))
    assert all(retained[2 * d - 2] >= d for d in range(1, 4097))
    print("no skips through n=8192 and endpoint bound through d=4096")


def check_penalties():
    # Only the published truth tables, with no circuit or formulation.
    for a, b, z in product((0, 1), repeat=3):
        p = a * b - 2 * a * z - 2 * b * z + 3 * z
        assert p >= 0 and (p == 0) == (z == a * b)
    for a, z in product((0, 1), repeat=2):
        p = (a + z - 1) ** 2
        assert p >= 0 and (p == 0) == (z == 1 - a)
    for z in (0, 1):
        assert (z == 0) == (not z) and (1 - z == 0) == bool(z)
    print("§2 penalty zeros and signs checked on all Boolean rows")


if __name__ == "__main__":
    check_two_bits()
    check_lengths()
    check_penalties()
