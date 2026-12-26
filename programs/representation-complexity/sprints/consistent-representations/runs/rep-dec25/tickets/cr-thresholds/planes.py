"""Six half tilts. Integer checks for an independent affine-plane mixture."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, prod

# Multiplicity out of 1024, then four distinct six-bit vertices in decimal.
TYPES = (
    (729, (0, 1, 2, 3)),
    (87, (3, 6, 12, 9)),
    (135, (7, 56, 11, 52)),
    (63, (3, 5, 60, 58)),
    (9, (3, 15, 59, 55)),
    (1, (3, 12, 48, 63)),
)
BLOCKS = range(6)


def bit(v, i):
    return (v >> i) & 1


def equations(plane):
    a, b, c, d = plane
    assert len(set(plane)) == 4 and a ^ b ^ c ^ d == 0
    x, y = next((i, j) for i, j in combinations(BLOCKS, 2)
                if len({(bit(v, i), bit(v, j)) for v in plane}) == 4)
    tests = []
    for i in BLOCKS:
        if i in (x, y):
            continue
        possible = []
        for u, w in product(range(2), repeat=2):
            row = [i] + [x]*u + [y]*w
            parities = {sum(bit(v, j) for j in row) % 2 for v in plane}
            if len(parities) == 1:
                possible.append((row, parities.pop()))
        assert len(possible) == 1
        tests += possible
    assert len(tests) == 4
    assert set(plane) == {v for v in range(64)
                          if all(sum(bit(v, j) for j in row) % 2 == z
                                 for row, z in tests)}
    return tests


def profile():
    hist = Counter()
    for weight, plane in TYPES:
        equations(plane)
        for order in permutations(BLOCKS):
            for v in plane:
                hist[sum(bit(v, i) << j for j, i in enumerate(order))] += weight
    assert hist == {v: 720 * 3**(6-v.bit_count()) for v in range(64)}
    assert sum(hist.values()) == 720 * 4096
    print("profile:", [sum(hist[v] for v in hist if v.bit_count() == j)//720
                       for j in range(7)])
    assert 6*720 == 4320
    assert Fraction(48, 100**2) + Fraction(1, 256) < Fraction(1, 100)
    rho = Fraction(3, 4)**6
    assert (8*rho-1-Fraction(8, 100))/(7*64*rho) == Fraction(163, 37800)


def finite(n):
    # Exchangeability after the uniform block permutation means that overlap
    # on the sorted count orbits is exactly whole-word overlap. We compute
    # a lower bound by rounding DOWN each normalized contribution.
    rows = list(product(range(n+1), repeat=6))
    sizes = [prod(comb(n, j) for j in r) for r in rows]
    orbits = [tuple(sorted(r)) for r in rows]
    target, lower = Counter(), Counter()
    for i, r in enumerate(rows):
        target[orbits[i]] += sizes[i]*3**sum(j % 2 == 0 for j in r)
    denom = 4096 * 2**(6*(n-1))
    assert sum(target.values()) == denom
    assert denom == 1024 * 2**(6*n-4)
    precision = 1 << 56
    labels = 0
    for mult, plane in TYPES:
        tests = equations(plane)
        mass, obs = Counter(), []
        for i, r in enumerate(rows):
            z = tuple(sum(r[j] for j in row) for row, _ in tests)
            obs.append(z)
            if all(v % 2 == b for v, (_, b) in zip(z, tests, strict=True)):
                assert all((2*v-len(row)*n)**2 <= 4*100**2*n
                           for v, (row, _) in zip(z, tests, strict=True))
                mass[z] += sizes[i]
        assert sum(mass.values()) == 2**(6*n-4)
        labels += len(mass)
        for key, card in mass.items():
            dist = [sum((a-b)**2 for a, b in zip(z, key, strict=True)) for z in obs]
            top = max(dist)
            totals = defaultdict(int)
            for i, delta in enumerate(dist):
                totals[orbits[i]] += sizes[i] << ((top-delta)*(6*n+8))
            norm = sum(totals.values())
            for orbit, weight in totals.items():
                lower[orbit] += mult * card * weight * precision // norm
    assert 0 <= denom*precision-sum(lower.values()) <= labels*len(target)
    overlap = sum(min(v*precision, lower[o]) for o, v in target.items())
    bound = 1 - Fraction(overlap, denom*precision)
    assert 0 <= bound < Fraction(1, 100)
    print(f"{n=} before permutations {labels=} orbits={len(target)} TV <= {bound}")


if __name__ == "__main__":
    profile()
    for size in (1, 2):
        finite(size)
