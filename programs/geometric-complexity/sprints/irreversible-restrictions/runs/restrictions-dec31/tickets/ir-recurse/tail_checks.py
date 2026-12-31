"""Exact check with a tail span that jumps under projection."""

from fractions import Fraction
from itertools import combinations

from checks import dot


def rank(rows):
    # Normalized pivots avoid growth in repeated products of rationals.
    basis = {}
    for v in rows:
        for i in range(len(v)):
            if v[i]:
                if i not in basis:
                    basis[i] = tuple(x / v[i] for x in v)
                    break
                v = tuple(x - v[i]*y for x, y in zip(v, basis[i]))
    return len(basis)


def trace(group, u):
    # Trace of the group projector compressed to the second noise bank.
    a, *rest = group
    aa, ta = dot(a, a), dot(a[-u:], a[-u:])
    if not rest:
        return Fraction(ta, aa)
    b, = rest
    bb, tb = dot(b, b), dot(b[-u:], b[-u:])
    ab, tab = dot(a, b), dot(a[-u:], b[-u:])
    det = aa * bb - ab * ab
    assert det > 0
    return Fraction(aa * tb + bb * ta - 2 * ab * tab, det)


def check():
    # Orthogonal projection keeps e0 + t e1 in the first two coordinates,
    # keeps both 8-dimensional noise banks and kills every target coordinate.
    # The tail vector e1 vanishes at t=0. Its projected line tends to R e0.
    u = 8
    coeff = [tuple(pow(j, i, 29) for i in range(2*u)) for j in range(1, 3*u+1)]
    assert rank([tuple(map(Fraction, c)) for c in coeff[u:]]) == 2*u
    count, worst = 0, Fraction(0)
    for shift in (0, 8, 16):
        t = Fraction(1, 2**shift)
        eps = t / 2**20
        tail = (t/(1+t*t), t*t/(1+t*t)) + (0,)*(2*u)
        assert tail[1] == t * tail[0] and tail[0] > 0
        projected = [tail]
        for c in coeff:
            # Include some leading noise on e0 so quotienting out the
            # projected tail matters for groups mixing both kinds of entry.
            x = c[2] / (1+t*t)
            projected.append((x, t*x) + c[:u] + tuple(eps * y for y in c[u:]))
        assert rank([tuple(map(Fraction, v)) for v in projected]) == 2*u+1
        for k in (1, 2):
            for group in combinations(projected, k):
                worst = max(worst, trace(group, u))
                count += 1
    # At most 1+3u groups. The leading bank and tail have combined
    # dimension at most 1+u. Thus at least u positive eigenvalues are small.
    assert (1+3*u) * worst < Fraction(1, 512)
    print("jump", count, "groups", "rank", 2*u+1, "trace bound below 1/512")


if __name__ == "__main__":
    check()
