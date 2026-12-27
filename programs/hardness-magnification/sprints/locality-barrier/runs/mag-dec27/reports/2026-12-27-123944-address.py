"""Controls for arbitrary address words. All arithmetic and moments are exact."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def times(x, y):
    """Binary polynomials, no modular reduction."""
    out = 0
    while x:
        if x & 1:
            out ^= y
        x >>= 1
        y <<= 1
    return out


def lift(x, n):
    return x | (times(times(x, x), x) << n)


def pairs():
    total = 0
    for n in range(1, 11):
        labels = [lift(x, n) for x in range(1 << n)]
        assert max(labels).bit_length() <= 4*n
        diffs = {x ^ y for x, y in combinations(labels, 2)}
        assert 0 not in diffs and len(diffs) == comb(len(labels), 2)
        total += len(diffs)
    print("distinct pairs across lengths", total)


def hashes():
    # All images of 0,1,2,3, a binary plane. The lifted nonzero vectors
    # are independent. Without the lift the fourth image is forced.
    assert len({lift(1, 2)*a ^ lift(2, 2)*b ^ lift(3, 2)*c
                for a, b, c in product(range(2), repeat=3)}) == 8
    for k in (4, 8, 16, 32):
        for lifted in (True, False):
            hist = Counter()
            even = 0
            for row in product(range(k), repeat=2 + int(lifted)):
                x, y = row[:2]
                entries = (0, x, y, row[-1] if lifted else x ^ y)
                counts = Counter(entries).values()
                hist[sum(comb(v, 2) for v in counts)] += 1
                even += int(all(v % 2 == 0 for v in counts))
            den = sum(hist.values())
            mean = Fraction(sum(c*f for c, f in hist.items()), den)
            var = sum((c-mean)**2*f for c, f in hist.items()) / den
            assert mean == Fraction(6, k)
            assert (var == mean*(1-Fraction(1, k))) == lifted
            assert even == 1 + 3*(k-1)
            if lifted and k >= 16:
                assert Fraction(even, den) <= Fraction(32, 9*k)
            print("labels, lift, parity bias, variance", k, lifted, Fraction(even, den), var)
    # On a full three-dimensional flat a linear map with nonzero kernel
    # gives only even loads. The lifted variance bound fails without lifting.
    unlifted = 1 - prod(1-Fraction(1 << i, 32) for i in range(3))
    assert unlifted > Fraction(32, 9*32)
    print("eight-point unlifted bias", unlifted)


def moments():
    # One shared bit and six private pairs. Use every Boolean truth table
    # on three bits and center each sign given its shared bit.
    # Keep integer numerators for 4*(sign - conditional mean).
    count = 0
    m = 6
    for function in product((-1, 1), repeat=8):
        for z in (0, 1):
            row = function[4*z:4*z+4]
            h = Counter({0: 1})
            values = [4*x - sum(row) for x in row]
            assert sum(values) == 0
            for _ in range(m):
                update = Counter()
                for s, mass in h.items():
                    for x in values:
                        update[s+x] += mass
                h = update
            assert sum(h.values()) == 4**m
            for r in range(1, 5):
                power = sum(s**(2*r)*mass for s, mass in h.items())
                bound = prod(range(1, 2*r, 2))*m**r
                assert power <= bound * 8**(2*r) * 4**m
                count += 1
    # Centering only in the unconditional law is insufficient.
    sums = [-m, m]
    assert sum(sums) == 0 and sum(v*v for v in sums) > 2*m
    print("conditional even-moment checks", count)


def gate_ledger():
    # Power-of-two lengths, one AND per coefficient product at size 1,
    # three half products, at most 8n further XORs per multiplication.
    for h in (8, 12, 16, 20, 24, 28, 32):
        n = 1 << h
        b, trials = h+2, n//1024
        chunks = (4*n+h-1)//h
        lift_cost = 1
        for depth in range(1, h+1):
            lift_cost = 3*lift_cost + 32*(1 << depth)
        # Pad the polynomial multiplication to 2n, since one operand is x^2.
        layers = 4*chunks*((1 << h)+trials*b)
        lookups = trials*(3*(1 << b) + b + 4)
        cost = lift_cost + layers + lookups + 2
        if h >= 24:
            assert cost < n*n
        print("log n, gate fraction upper bound", h, round(cost/(n*n), 6))


if __name__ == "__main__":
    pairs()
    hashes()
    moments()
    gate_ledger()
