"""Small exact controls for the robust dyadic obstruction. Integer arithmetic only."""
from itertools import product
from math import gcd


def incidence(d):
    labels = list(product(range(3), repeat=d))
    return [[i for i, x in enumerate(labels) if all(a != b for a, b in zip(x, y))]
            for y in labels]


def transform(rows, v):
    return [sum(v[i] for i in row) for row in rows]


def lee(d, L):
    rows = incidence(d)
    minimum = None
    hamming = None
    exact = 0
    for v in product(range(L), repeat=len(rows)):
        z = [a % L for a in transform(rows, v)]
        r = sum(min(a, L-a) for a in z)
        if r == 0:
            exact += 1
            denominator = L // gcd(L, *v)
            assert sum(a > 0 for a in v) >= 3**(denominator.bit_length()-1) or not any(v)
        else:
            minimum = r if minimum is None else min(minimum, r)
            weight = sum(a != 0 for a in z)
            hamming = weight if hamming is None else min(hamming, weight)
    assert minimum == 2**d
    return exact, minimum, hamming


def perturb():
    # Each numerator has denominator 4096. Start on a dyadic grid, then
    # perturb or choose odd eighths to check both sides of the hypothesis.
    rows = incidence(2)
    scale = 4096
    tests = passed = 0
    for s in range(1, 10):
        for digits in product(range(4), repeat=min(s, 4)):
            for step in (1, 17, 512):
                v = [scale*(4+digits[i % len(digits)])//4 + step*(-1)**i
                     for i in range(s)] + [0]*(9-s)
                out = transform(rows, v)
                rounded = [(a + scale//2)//scale for a in out]
                err = sum(abs(a-scale*b) for a, b in zip(out, rounded))
                tests += 1
                # Stronger sufficient hypothesis using s^2.
                if 8*s*s*err >= scale * 4:
                    continue
                passed += 1
                # Explicit inverse, four times the multiplicities.
                labels = list(product(range(3), repeat=2))
                inv = [sum((-1)**sum(a == b for a, b in zip(x, y))*v0
                           for y, v0 in zip(labels, rounded)) for x in labels]
                assert transform(rows, inv) == [4*b for b in rounded]
                assert not any(inv[s:])
                assert all(abs(4*a - scale*b) <= err for a, b in zip(v, inv))
                assert 3**((4//gcd(4,*inv)).bit_length()-1) <= s
    assert 0 < passed < tests
    return tests, passed


def entire_support():
    rows = incidence(2)
    for mask in range(1, 1 << 9):
        support = [int(mask >> i & 1) for i in range(9)]
        n = sum(x > 0 for x in transform(rows, support))
        # Check the sharp cardinality lower bound, rounded up on this finite range.
        assert n >= (4, 6, 6, 7, 8, 8, 9, 9, 9)[sum(support)-1]
    return 511


if __name__ == "__main__":
    assert transform(incidence(1), (3, 1, 1)) == [2, 4, 4]
    print("mod 4 counterexample", [x % 4 for x in transform(incidence(1), (3, 1, 1))])
    for d, L in ((1, 4), (2, 2), (2, 4)):
        print("depth, modulus, exact residual vectors, minimum Lee and Hamming weights",
              d, L, *lee(d, L))
    print("perturbations total and below threshold", *perturb())
    print("nonempty supports", entire_support())
