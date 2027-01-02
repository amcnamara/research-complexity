"""Exact checks on matching, the two distances and signed corrections."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import prod


def matching_diagonal():
    # Block i comprises its odd cut and 19 private mates.
    cuts = [set(range(38*i, 38*i+19)) for i in range(3)]
    matrix = []
    for i in range(3):
        matching = []
        for j, cut in enumerate(cuts):
            left = sorted(cut)
            right = [v+19 for v in left]
            if i == j:
                matching.extend(zip(left, right))
            else:
                matching.append((left[0], right[0]))
                for vertices in (left, right):
                    matching.extend(zip(vertices[1::2], vertices[2::2]))
        assert sorted(x for e in matching for x in e) == list(range(114))
        matrix.append([sum((a in cut) != (b in cut) for a, b in matching)
                       for cut in cuts])
    assert matrix == [[19 if i == j else 1 for j in range(3)] for i in range(3)]
    orders = 0
    for s, t in product(permutations((1, 2, 3)), repeat=2):
        k = s.index(3)
        i, j = sorted((a for a in range(3) if a != k), key=t.__getitem__)
        assert s[i]*t[i] <= min(s[i]*t[j], s[k]*t[j], s[k]*t[i])
        orders += 1
    print("Matching block", matrix, "order pairs", orders)


def reflect(x):
    a = 0
    for i, bit in enumerate(reversed(x)):
        a = (2*bit-1) * (2**i+a)
    return a


def paths():
    words = list(product((0, 1), repeat=3))
    count = 0
    for x, y, w, z in product(words, repeat=4):
        pairs = ((x, y), (x, z), (w, z), (w, y))
        if any(a == b for a, b in pairs):
            continue
        for d, e in ((lambda a, b: sum(i != j for i, j in zip(a, b)), Q(1, 2)),
                     (lambda a, b: (reflect(a)-reflect(b))**2, Q(2))):
            value, p, q, r = (d(a, b)-e for a, b in pairs)
            assert min(value, p, q, r) >= e and value <= 6*(p+q+r)
            count += 1
    print("Shifted cross paths", count)


def correction():
    eta = Q(1, 17)
    scalars = [Q(i, 5) for i in range(-5, 6)]
    for x, y in product(scalars, repeat=2):
        u, v = eta*x, y
        assert min(eta-u, eta+u, 1+v, 1-v) >= 0
        assert eta-u*v == ((eta-u)*(1+v)+(eta+u)*(1-v))/2
    vec = [a for a in product(scalars, repeat=2) if sum(x*x for x in a) <= 1]
    for (x, y), (a, b) in product(vec, repeat=2):
        left = ((1, -x, -y), (-x, 1, 0), (-y, 0, 1))
        right = ((2-a*a-b*b, a, b), (a, a*a, a*b), (b, a*b, b*b))
        assert sum(Q(left[i][j]*right[j][i], 2)
                   for i, j in product(range(3), repeat=2)) == 1-x*a-y*b
    # A positive polynomial is a nonnegative sum of monomials.
    count = 0
    for d in range(1, 6):
        for z in product((1, 2, 3), repeat=d):
            for e in (Q(1, 2*d), Q(1, 2**57)):
                assert (1-d*e)*prod(z) <= prod(a-e for a in z) <= prod(z)
                count += 1
    print("Scalar splits", len(scalars)**2, "trace pairs", len(vec)**2, "monomials", count)


if __name__ == "__main__":
    matching_diagonal()
    paths()
    correction()
