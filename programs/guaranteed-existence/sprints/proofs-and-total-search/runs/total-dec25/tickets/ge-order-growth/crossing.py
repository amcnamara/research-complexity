"""Test all common comparison patterns of two two-row sets, including disjoint sets."""

from collections import Counter
from itertools import permutations
from math import comb, factorial, perm, prod
from ranks import build


def compare(weights, m, common):
    # Label sets A={0,1}, B={0,2} or {2,3}; agreement for identical sets is automatic.
    a = (0, 1)
    b = (0, 2) if common else (2, 3)
    h = 3 if common else 4
    left, right, base = Counter(), Counter(), Counter()
    for pos in permutations(range(m), h):
        # The factorial of the number of unused ranks is the same on every injection.
        # With one common row, its absolute rank fixes the size of the subset
        # of outside labels below it. Such subsets are equiprobable by symmetry.
        if common:
            key = (pos[0], pos[1] < pos[0], pos[2] < pos[0], pos[1] < pos[2])
            scale = weights[1].get((pos[0],), 0)
        else:
            key = tuple(pos[i] < pos[j] for i in a for j in b)
            scale = 1
        left[key] += weights[2].get(tuple(sorted(pos[i] for i in a)), 0)
        right[key] += weights[2].get(tuple(sorted(pos[i] for i in b)), 0)
        base[key] += scale
    assert all(sum(c.values()) == perm(m, h) for c in (left, right, base))
    assert left.keys() == right.keys() == base.keys()
    diff = [(k, left[k], right[k], base[k]) for k in left
            if left[k] != right[k] or left[k] != base[k]]
    print(m, common, len(left), len(diff), diff[:1])
    return diff


def threshold(d):
    """Weight of one completely specified common row event at saturation."""
    m = 2**d
    weights = build(d)
    slots = tuple(2**j for j in range(1, d))
    # Two labels below the first retained rank, with all other gaps unchanged.
    rest = prod(factorial(x-1) for x in slots)
    mass = 2 * rest * weights[-2][slots]
    assert weights[-2][slots] == prod(comb(2*x, x) for x in slots)
    assert rest * weights[-1].get((0,) + slots, 0) == 0
    assert rest * weights[-1][(1,) + slots] == mass
    assert mass * 2**comb(d, 2) == factorial(m)
    print(d, m, weights[-2][slots], factorial(m) // mass)


if __name__ == '__main__':
    print("ranks common_row patterns discrepancies first_example")
    for d in (2, 3, 4):
        w = build(d)
        for joint in (False, True):
            differences = compare(w, 2**d, joint)
            assert len(differences) == ((6 if joint else 14) if d == 2 else 0)
            if d == 2 and not joint:
                assert ((True,)*4, 0, 24, 4) in differences
    print("depth ranks retained_weight inverse_discrepancy")
    for d in range(1, 6):
        threshold(d)
