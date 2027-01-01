"""Exact, fixed checks of identities, signs and hypotheses. No rank estimation."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from pathlib import Path
from runpy import run_path


def six_lists(stats):
    # Use the published verification primitive, frozen at 678715040.
    source = Path(__file__).resolve().parents[1] / "tp-check-threshold" / "stress.py"
    assert sha256(source.read_bytes()).hexdigest() == (
        "10588320496880c05b3aa1c9d0dd53142de6dc1f50887bb7a745c38d46736a31"
    )
    six = run_path(str(source))["six"]
    words = list(product((0, 1), repeat=3))
    index = {w: i for i, w in enumerate(words)}
    patterns = set()
    for mask in range(1, 255):
        def yes(x):
            return mask >> index[x] & 1

        eta, value = six(2, yes, lambda i, a, b: int(a != b))
        e = eta/2
        assert e == Q(1, 32)
        cuts = []
        for x, y in product(words, repeat=2):
            if not yes(x) or yes(y):
                continue
            changed = tuple(int(a != b) for a, b in zip(x, y))
            dist = sum(changed)
            val = value(x, y)
            assert val == dist - 2*e
            cuts.append((changed, dist, val))
        stats["three-bit cuts"] += 1
        for (a, ha, va), (b, hb, vb) in product(cuts, repeat=2):
            patterns.add((a, b))
            assert (va*hb + ha*vb)/2 + e*e == (ha-e)*(hb-e)
            stats["square entries"] += 1
    assert len(patterns) == 49
    stats["ordered mismatch patterns"] = len(patterns)


def chi(mask, w):
    return (-1)**((mask & w).bit_count())


def parity(stats):
    n = 8
    a = [w for w in range(1 << n) if w.bit_count() % 2]
    b = [w for w in range(1 << n) if not w.bit_count() % 2]
    bits = [1 << j for j in range(n)]

    def coef(words, bit, f):
        return Q(sum(chi(bit, w)*f(w) for w in words), len(words))

    # Masks of size <=3 and their products with a singleton have size <=4.
    # Their pairing with a singleton cannot reach the full 8-bit parity.
    for mask in range(1, 1 << n):
        if mask.bit_count() > 3:
            continue
        for s, extra in product((-1, 1), bits):
            def row(w):
                return int(chi(mask, w) == s)

            def col(w):
                return (1-row(w))*(2+chi(extra, w))

            assert all(row(w)*col(w) == 0 for w in range(1 << n))
            for bit in bits:
                result = -coef(a, bit, row)*coef(b, bit, col)
                assert result >= 0 and (result > 0) == (bit == mask)
                stats["one-sided parity probes"] += 1
    for i, j in product(bits, repeat=2):
        # Twice X at e=1/2. The contracted table is the identity.
        val = -Q(sum(chi(i, u)*chi(j, v)*(2*(u ^ v).bit_count()-1)
                     for u, v in product(a, b)), len(a)*len(b))
        assert val == int(i == j)
        stats["target probe entries"] += 1

    # Two-sided modulation preserves disjoint supports but spoils the sign.
    def f(w):
        return (chi(3, w) == 1)*(2+chi(1, w))

    def g(w):
        return (chi(3, w) == -1)*(2+chi(1, w))

    assert all(f(w)*g(w) == 0 for w in range(1 << n))
    assert -coef(a, 1, f)*coef(b, 1, g) == Q(-1, 4)
    stats["wrong-sign examples"] += 1


def projected(stats):
    # Z has rows (a,b,c),(d,0,0),(0,e,0). The first two columns give
    # maximal possible image dimension 2+1+1. Missing range = first axis.
    for a, b, c, d, e in product(range(-2, 3), repeat=5):
        z = ((a, b, c), (d, 0, 0), (0, e, 0))
        if all(not any(row[:2]) for row in z):
            assert not any(z[1]) and not any(z[2])
            stats["common range cases"] += 1

    # Coefficient P of the first nonzero determinant degree in u adj(G+uI)
    # for G=0, a single free column (1,2), and G=I respectively.
    for (a, b, c), expected in [((0, 0, 0), (1, 0, 1)),
                                ((1, 2, 4), (4, -2, 1)),
                                ((1, 0, 1), (0, 0, 0))]:
        det = (a*c-b*b, a+c, 1)
        j = next(i for i, v in enumerate(det) if v)
        p, q, r = ((0, 0, 0), (c, -b, a), (1, 0, 1))[j]
        assert (p, q, r) == expected
        assert (p*a+q*b, p*b+q*c, q*a+r*b, q*b+r*c) == (0, 0, 0, 0)
        assert (p*p+q*q, p*q+q*r, q*q+r*r) == tuple(det[j]*v for v in expected)
        stats["Gram projection cases"] += 1

    # Two old products: (x+1)(y+2) - (x+1)y = 2(x+1).
    # Check propagation to signed combinations that keep the new slack >= 0.
    for weights in product(range(-2, 3), repeat=3):
        a = sum((i+1)*s for i, s in enumerate(weights))
        if a < 0:
            continue
        for y in range(4):
            assert a*(y+2) + a*(-y) == 2*a >= 0
            stats["replacement identities"] += 1


if __name__ == "__main__":
    counts = Counter()
    six_lists(counts)
    parity(counts)
    projected(counts)
    print(dict(counts))
