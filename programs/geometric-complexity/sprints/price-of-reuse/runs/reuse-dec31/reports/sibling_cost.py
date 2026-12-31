"""Exact finite controls for the sibling entropy and affine cancellation arguments."""
from fractions import Fraction
from itertools import product, combinations


def local_block():
    # Data blocks are disjoint pairs. Check all pairs of masks and both payloads.
    masks = list(product((0, 1), repeat=2))
    basis = ((1, 2), (1, 3))
    checks = 0
    for a, v, j, p in product(masks, masks, range(2), range(2)):
        out = [0, 0]
        for w, step in product(masks, range(2)):
            x, y = (a[i]-w[i] for i in range(2))
            coordinates = (3*x-y, y-2*x)
            for coef, column in zip(coordinates, basis):
                assert bool(coef) == (a != w)
                if coef:
                    assert w != a  # the reading vanishes at every activating mask
                if v == w and step == j == p:
                    for i in range(2):
                        out[i] += coef*column[i]
        assert out == [(a[i]-v[i]) * (p == j) for i in range(2)]
        checks += 1
    for a, b, c in combinations(masks, 3):
        assert (a[0]-c[0])*(b[1]-c[1]) != (a[1]-c[1])*(b[0]-c[0])
    return checks


def support_events():
    # Every activation pattern of three slots on four masks.
    checks = 0
    for activation in product(range(8), repeat=4):
        good = 0
        for active in activation:
            if all(sum((other & j) == j for other in activation)*12**j.bit_count() >= 4
                   for j in range(1, 8) if active & j == j):
                good += 1
        assert 3*good >= 8
        checks += 1
    # A single rare singleton event must be removable even on much larger cubes.
    for d in range(4, 15):
        b = 3
        counts = {0: 2**d-3, 1: 1, 2: 1, 4: 1}
        bad = 0
        for active, mass in counts.items():
            if any(sum(q for mask, q in counts.items() if mask & j == j) *
                   (4*b)**j.bit_count() < 2**d
                   for j in range(1, 8) if active & j == j):
                bad += mass
        assert bad == 3 and 3*bad <= 2**d
        checks += 1
    return checks


def area():
    # Two-stage finite path check for the single-use budget against duplicates.
    count = 0
    for first, left, right in product(range(8), repeat=3):
        # The two possible histories may reuse slots on different branches.
        if first & (left | right):
            continue
        a, b = (first | left).bit_count(), (first | right).bit_count()
        assert Fraction(a+b, 2) <= 3
        count += 1
    return count


if __name__ == "__main__":
    print("mixed checks", local_block(), "support patterns", support_events(),
          "branch budgets", area())
