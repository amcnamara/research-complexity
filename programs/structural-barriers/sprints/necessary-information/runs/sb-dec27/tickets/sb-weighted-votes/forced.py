"""Check the product incidence, rectangle areas and simultaneous misses."""

from fractions import Fraction
from itertools import product
from math import prod


def check(t):
    n = t + 1
    # Use zero for the distinguished symbol one of the proof.
    symbols = range(n)
    dims = range(t)
    words = list(product(symbols, repeat=t))
    sizes = list(product(range(1, n+1), repeat=t))
    areas = {s: prod(s)*sum(n-v for v in s) for s in sizes}
    largest = max(areas.values())
    assert [s for s, area in areas.items() if area == largest] == [(t,)*t]
    assert largest == t**(t+1)
    unit = Fraction(1, t**(t-1))
    w = unit*n**t
    assert w*largest == n**t*t*(n-1)

    # R_a is a product of coordinate complements. Keep the whole mask
    # on X, rather than the shorter mask used in the repair lemma.
    allows = {}
    for j, v in product(dims, symbols):
        allows[j, v] = sum(1 << i for i, x in enumerate(words) if x[j] != v)
    masks = {}
    for a in words:
        mask = (1 << len(words))-1
        for j in dims:
            mask &= allows[j, a[j]]
        assert mask.bit_count() == t**t
        masks[a] = mask
    assert len(set(masks.values())) == len(words)
    active = {masks[a] for a in words if a[0] == 0}
    assert len(active) == n**(t-1)
    assert unit*len(active) < 3
    assert all(mask & ~allows[0, 0] == 0 for mask in active)

    # For a given question, reconstruct every covered pair's multiplicity.
    pairs = 0
    for (j, v), live in allows.items():
        terms = [masks[a] for a in words if a[j] == v]
        mult = [0]*len(words)
        for incid in terms:
            while incid:
                point = incid & -incid
                mult[point.bit_length()-1] += 1
                incid -= point
        for i, val in enumerate(mult):
            assert unit*val == (live >> i & 1)
            pairs += int(val > 0)

    # Distinct exclusions in the same coordinate have zero common miss.
    # Enumerate all remaining sets and use price 1/3.
    tests = 0
    for request in product([-1, *symbols], repeat=t):
        required = [(j, v) for j, v in enumerate(request) if v != -1]
        h = len(required)
        miss = prod(Fraction(1, 2) if v == 0 else Fraction(1, 2*t)
                    for j, v in required)
        live_weight = unit*(n**t - (n-1)**h*n**(t-h))
        assert live_weight <= 3*h and miss <= Fraction(1, 2**h)
        tests += 1
    label_one = sum(prod(Fraction(1, 2) if v == 0 else Fraction(1, 2*t)
                         for v in x) for x in words if x[0] == 0)
    assert label_one == Fraction(1, 2)
    print(f"product t={t}: w={w}, unit={unit}, masks={len(active)}, "
          f"active weight={unit*len(active)}, pairs={pairs}, misses={tests}")


if __name__ == "__main__":
    for t in (2, 3, 4):
        check(t)
