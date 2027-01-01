"""Exact checks on finite block contrasts and the projected Gram estimate."""

from fractions import Fraction as F
from itertools import combinations, product


def gram():
    # Orthogonal projection onto the 3-dimensional complement of the constant.
    # Two blocks of size two with two independent sign vectors each.
    r = 4
    count = mean = 0
    for bits in product((-1, 1), repeat=8):
        vec = [[bits[2*i+j % 2] if j//2 == i//2 else 0 for j in range(r)]
               for i in range(4)]
        err = 0
        for i, u in enumerate(vec):
            for j, v in enumerate(vec):
                inner = sum(a*b for a, b in zip(u, v))-F(sum(u)*sum(v), 4)
                err += (inner-F(3, 2)*(i == j))**2
        count += 1
        mean += err
    assert mean/count <= 8*3
    return count, mean/count


def supports(m=5, size=4):
    # A unit contrast has coordinates (+1,-1)/sqrt(2). The integer
    # coefficients below absorb its normalization into the signed test.
    r = (m+1)*size
    powers = tuple(product((0, 1), repeat=m))
    base = tuple((-1)**(i//3) for i in range(r))
    rows = []
    for a in powers:
        hit = (1,)+a
        signs = [base[i] if hit[i//size] or i % size < size//2 else -base[i]
                 for i in range(r)]
        mask = tuple(2*i+(s == -1) for i, s in enumerate(signs))
        rows.append((a, mask, tuple(combinations(mask, 2))))
    empty = single = tests = 0
    for b in powers:
        coeff = (1,) + tuple(-j for j in b)
        v = [base[i]*coeff[i//size]*s for i in range(r) for s in (1, -1)] + [0]*r
        for a, mask, edges in rows:
            # The homogeneous linear form on the actual pair vector.
            z = sum((v[i]**2 + v[j]**2)+2*(r-1)*v[i]*v[j] for i, j in edges)
            z = F(z, (r-1)*size**2)
            shared = sum(i*j for i, j in zip(a, b))
            assert z == F(sum(v[i] for i in mask)**2, size**2) == (1-shared)**2
            empty += shared == 0
            single += shared == 1
            for h, d in product((F(0), F(1, 3), F(1)), (F(3, 4), F(1), F(23, 2))):
                deficit = h+z/d
                assert d*(1-h) + d*deficit == d+z
                tests += 1
    return len(rows)**2, empty, single, tests


def radial():
    # Vary exterior heights. Every side direction is a scaled convex
    # combination of an upper ray and the negative of the same interior law.
    size = 0
    for t, s, v, g in product(range(9), range(1, 17), range(13), range(17)):
        top, apex = F(v, 11), F(g, 3)
        side = F(s, 8)*((1-F(t, 8))*top-F(t, 8)*apex)
        assert side >= -2*apex
        size += 1
    return size


if __name__ == "__main__":
    print("sign choices, mean squared Gram error", *gram())
    print("readings, disjoint, single, slack identities", *supports())
    print("side evaluations", radial())
