"""Block projection, incidence, and one-bit controls for grid.md."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from random import Random

from slices import coefficients


def orientations(r):
    # An oriented pass has a single 1 in each pair.
    return [sum(1 << (2*i+e) for i, e in enumerate(t))
            for t in product((0, 1), repeat=r)]


def submasks(mask):
    x = mask
    while True:
        yield x
        if not x:
            return
        x = (x-1) & mask


def prices(r):
    passes = orientations(r)
    signed = F(4**r-2**r+1, 2**r)
    actual = F(2*r+1, 2)
    peaks = [F(0), F(0)]
    for mask in range(1 << (2*r)):
        for wanted in submasks(mask):
            # Full enumeration, including all polarities, using direct face sums.
            c = [int((x & mask) == wanted) for x in range(1 << (2*r))]
            sums = [0, 0]
            for v in passes:
                for free in passes:
                    slope = sum((-1)**d.bit_count() * c[v ^ d] for d in submasks(free))
                    base = c[v] - slope
                    assert abs(base) <= 1 and abs(slope) <= 1
                    sums[0] += max(abs(base)*signed.denominator,
                                   abs(slope)*signed.numerator)
                for i in range(2*r):
                    base = c[v ^ (1 << i)]
                    slope = c[v] - base
                    sums[1] += max(abs(base)*actual.denominator,
                                   abs(slope)*actual.numerator)
            for j, (factor, size) in enumerate(((signed, 4**r), (actual, 2**r * 2*r))):
                cost = F(sums[j], size*factor.denominator)
                assert cost <= 1
                if mask:
                    peaks[j] = max(peaks[j], cost)
    assert peaks == [1, 1]
    print(f"r={r}: {3**(2*r)} terms, factors {signed}, {actual}, both attained locally")


def degree_test(v, q, b):
    a = coefficients(v)
    n = 2*q-1
    assert len(v) == 2**n and v[0] == 0
    assert all(v[s] == 2**b for s in range(len(v)) if s.bit_count() == q)
    layer = sum(c * comb(n-s.bit_count(), q-s.bit_count()) for s, c in a.items()
                if s.bit_count() <= q)
    assert layer == 2**b * comb(n, q)
    assert any(q//(2**b) <= s.bit_count() <= q for s in a)


def one_bit():
    # All fillings of the pass cube with q=2, independent at the four mixed rows.
    for choices in product(range(3), repeat=4):
        a, b, c, d = choices
        degree_test([0, a, b, 2, c, 2, 2, d], 2, 1)
    # For q=4 the alternating sum on every old four-block face can be zero.
    scaled = [0, 0, 1, 2, 2, 0, 0, 0]
    assert sum((-1)**i * comb(4, i)*scaled[i] for i in range(5)) == 0
    w = [scaled[x.bit_count()] for x in range(128)]
    degree_test(w, 4, 1)
    assert all(s.bit_count() != 4 for s in coefficients(w))
    print("81 ternary fillings and the vanishing old four-block test passed")


def correlated():
    # q=4, r=2. A fixed answer table on raw rows is generated on demand.
    # This can distinguish rows even with the same pass pattern.
    blocks = orientations(2)
    rng = Random(20261229)
    mixed = {}
    negative = overshoot = False
    for _ in range(12):
        pins = [(rng.choice(blocks), rng.choice(blocks)) for _ in range(7)]
        rows = [[(v ^ d, d == 0, 1 if d == 0 else (-1)**(d.bit_count()+1))
                 for d in submasks(free)] for v, free in pins]
        values, weights = [0]*128, [0]*128
        for sample in product(*rows):
            x = tuple(e[0] for e in sample)
            s = sum(e[1] << i for i, e in enumerate(sample))
            z = prod(e[2] for e in sample)
            if not s:
                value = 0
            elif s.bit_count() == 4:
                value = 2
            else:
                if x not in mixed:
                    mixed[x] = rng.randrange(3)
                value = mixed[x]
            values[s] += z*value
            weights[s] += z
        assert set(weights) == {1}
        degree_test(values, 4, 1)
        negative |= min(values) < 0
        overshoot |= max(values) > 2
    assert negative and overshoot
    print("12 signed projections of one mixed table gave both signs and overshoot")


def counts():
    for k in range(1, 10):
        q = 2**k
        assert comb(2*q-1, q) % 2 == 1
        for b in range(k+1):
            d = 2**(k-b)
            for i in range(1, d):
                assert comb(2*q-1-i, q-i) % (2**(b+1)) == 0
            assert comb(2*q-1-d, q-d) % (2**(b+1)) == 2**b
            # The modular degree bound is sharp when the range is dropped.
            v = comb(q-1, d-1)
            assert v % 2 and comb(q, d) == (2**b)*v
            a = next(x for x in range(d) if (x*v-1) % d == 0)
            c = (1-a*v)//d
            assert a*comb(q, d)+c*q == 2**b
            if d == 2 and q >= 4:
                assert c < 0
        values = [1-F((q-s)**2, q*q) for s in range(2*q)]
        assert all(0 <= v <= 1 and q*q % v.denominator == 0 for v in values)
        assert values[0] == 0 and values[q] == 1 and values[1].denominator == q*q
    print("Incidences, unbounded-grid controls and quadratic denominators through k=9 passed")


def denominators():
    for k in range(2, 10):
        q = 2**k
        available = set()
        # The smaller summand has coefficient q(q-1)/2.
        limit = 2*q**2//(q*(q-1))
        for a, c in product(range(limit+1), repeat=2):
            Q = (a*q*(q+1)+c*q*(q-1))//2
            if 1 <= Q <= q**2:
                available.add(Q)
                for w in range(1-q, q+1):
                    gap = a*w*(w+1)+c*w*(w-1)
                    assert gap % 2 == 0 and 0 <= gap <= 2*Q
        assert available == {q*(q-1)//2, q*(q+1)//2, q*(q-1), q*q}
        assert [n for n in available if n & (n-1) == 0] == [q*q]
    print("General-denominator list and ranges through k=9 passed")


if __name__ == "__main__":
    for r in (1, 2, 3):
        prices(r)
    one_bit()
    correlated()
    counts()
    denominators()
