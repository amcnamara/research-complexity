"""All invariant directed charges on small one-coordinate sections."""
from itertools import product, permutations
from math import gcd
from fractions import Fraction


def names(z, w):
    return [tuple((x >> i) & 1 for x in (b+z, b) for i in range(w))
            for b in range(1 << w) if 0 <= b+z < (1 << w)]


def reduce_row(a, basis):
    # Fraction-free elimination on the row space, including tests of membership.
    for i, x in enumerate(a):
        if x:
            if i not in basis:
                return i, a
            row = basis[i]
            a[i:] = [row[i]*p - x*q for p, q in zip(a[i:], row[i:])]
            g = gcd(*a[i:])
            if g > 1:
                a[i:] = [p//g for p in a[i:]]
    return None, a


def restrictions(w):
    scalars = [1, 3, 5, 7, 2, 6, 10, 14]
    signs = [1, -1, -1, 1]
    size = 4*w
    place = [s * (1 << j) for j in range(w) for s in signs]
    checks = pairs = 0
    for u, t0 in product(scalars, repeat=2):
        z = 16+u
        t = -t0
        d = z-t
        basis = {}
        for x, y in product(names(z, w), names(t, w)):
            row = [0]*size
            for i, (a, b) in enumerate(zip(x, y)):
                if a != b:
                    row[4*(i % w) + 2*(i//w) + b] = 1
            assert sum(a*l for a, l in zip(row, place))*d == d*d
            i, rem = reduce_row(row, basis)
            if i is not None:
                basis[i] = rem
            pairs += 1
        for i in range(size):
            # Every oriented slot exists on this pair of fibers.
            assert any(a[i] for a in basis.values())
            target = [0]*size
            target[i] = 1
            if z % 2 == t % 2:
                if i < (4 if z % 2 else 8):
                    continue
                # Entry is fixed on every solution if evaluation kills the kernel.
            else:
                # For a mixed pair the higher places share the same
                # coefficient c, taken here from the positive field at index 1.
                if i >= 4:
                    target[4] -= place[i]//2
                else:
                    target[i] *= 2
                    target[4] += d-signs[i]
                    assert sum(a*l*d for a, l in zip(target, place)) == 2*d*d
            assert reduce_row(target, basis)[0] is None
            checks += 1
    return pairs, checks


def obstruction():
    # All small integral biaffine mixed coefficients, both signs. If the
    # low-reading table has rank <=1 the translation is forced everywhere.
    count = 0
    for s in (-1, 1):
        for xs, ys in [([1, 3, 5], [-2, -6, -10]), ([2, 6, 10], [-1, -3, -5])]:
            for a, b, c, e in product(range(-2, 3), repeat=4):
                def p(x, y):
                    return (x-y)**2 - (x-y-s)*(a*x*y+b*x+c*y+e)
                minors = [p(x, y)*p(u, v)-p(x, v)*p(u, y)
                          for (x, u), (y, v) in product(permutations(xs, 2),
                                                       permutations(ys, 2))]
                assert (not any(minors)) == ((a, b, c, e) == (0, 1, -1, s))
                count += 1
    return count


def in_cone():
    # r=3, nine labels. Uniform clique sum plus a perturbation of edge 01.
    # Weights for a unit perturbation according to the number of endpoints.
    from itertools import combinations
    counts = [Fraction(1, 105), Fraction(-1, 42), Fraction(1, 7)]
    tests = 0
    for u in (1, 3, 5, 7, 2, 6, 10, 14):
        weights = {e: 0 for e in combinations(range(9), 2)}
        for clique in combinations(range(9), 3):
            coeff = Fraction(16, 7) + u*counts[len({0, 1}.intersection(clique))]
            assert coeff >= 0
            for e in combinations(clique, 2):
                weights[e] += coeff
        for e, value in weights.items():
            assert value == 16 + (u if e == (0, 1) else 0)
            tests += 1
    return tests


if __name__ == "__main__":
    print("Names and restrictions", restrictions(6))
    print("Mixed polynomials", obstruction())
    print("Clique coordinates", in_cone())
