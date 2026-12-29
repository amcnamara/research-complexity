"""Finite checks of the two-bit identities, normal counts and slot costs.
No search for a circuit or solutions on a matrix.
"""
from itertools import product
from fractions import Fraction


def two_bits():
    # High bit is X, low bit Y. First kernel projects to the X line.
    forced = crossed = reversed_roles = 0
    for p, p1, v, v1 in product(range(4), repeat=4):
        w = ((1 ^ (p1 >> 1)) << 1) | (1 ^ (p & 1))
        left = {b for b in range(2) if v ^ (b * (p ^ w)) in (0, 2)}
        right = {b for b in range(2) if v1 ^ (b * (p1 ^ w)) in (0, 1)}
        assert left == {v & 1} and right == {v1 >> 1}
        forced += 1
        reversed_roles += left == {1} and right == {0}
    # Across cuts the two kernel images need not use different lines.
    # a = image of the earlier kernel witness. h = image of p + w.
    for y, xh, v, p, w, nu, mu in product(range(2), range(2), range(4),
                                         range(4), range(4), range(2), range(2)):
        h = 2*xh + 1
        a = 2*(1 ^ (y & xh)) + y
        assert {0, a, h, a ^ h} == set(range(4))
        if (v ^ nu*w) & 1:
            z = p ^ mu*w
            for x in range(2):
                shift = 2*x + (1 ^ (z & 1))
                extra = z ^ shift
                assert {0, 2, extra, extra ^ 2} == set(range(4))
                assert v ^ nu*w not in (0, 2)
                assert v ^ nu*w ^ extra in (0, 2)
                crossed += 1
    return forced, reversed_roles, crossed


def clock():
    checks = 0
    for b in range(2, 9):
        for row in range(1, 1 << b):
            for j in range(b):
                if not (row >> j) & 1:
                    continue
                for word in range(1 << b):
                    # Replacing c_l by c_l + r_l c_j is its own inverse.
                    z = word ^ ((((word & row & ~(1 << j)).bit_count()) & 1) << j)
                    assert (row & z).bit_count() % 2 == (word >> j) & 1
                    checks += 1
    return checks


def loss():
    pairs = 0
    # A lost word has >e new coefficients in both groups. If overlap <=e
    # their difference is nonempty, even with arbitrary coincidences.
    for e in range(1, 7):
        used = [x for x in range(1 << (2*e)) if x.bit_count() > e]
        for overlap in range(e+1):
            for x in used:
                assert x >> overlap
                pairs += len(used)
    return pairs


def spread():
    # Check the nonnegative character expansion with one short relation.
    checked = 0
    for d in range(2, 8):
        cols = [1 << j for j in range(d)] + [(1 << d)-1]
        weights = []
        for x in range(1 << d):
            w = 1
            for c in cols:
                w *= 9 if (x & c).bit_count() % 2 == 0 else 7
            weights.append(w)
        for a in range(1, d+1):
            lhs = Fraction(sum(weights[::1 << a]), (1 << d) * 8**len(cols))
            rhs = Fraction(0)
            for chosen in range(1 << len(cols)):
                z = 0
                for j, c in enumerate(cols):
                    if (chosen >> j) & 1:
                        z ^= c
                if z < 1 << a:
                    rhs += Fraction(1, (1 << a) * 8**chosen.bit_count())
            assert lhs == rhs
            checked += 1
    return checked


def sizes():
    checks = 0
    for ell in range(16, 181):
        P = 1 << ell
        for H in {1, 2, 7, ell, ell*ell, ell**3}:
            d = P//(128*(H+1))
            if d < 128*H or d < 2*H+10:
                continue
            for g in {16, ell, max(16, ell//2)}:
                K, M, W = 15*P, 16*P, 2*H+10
                spares = P-4*d-1-g
                assert K+d-1+d+2*d+2+spares+g == M
                assert 4*d+2+spares <= P+2*g
                offered = K+64*d+2*d*W+(H+1+W)*d+8*d+spares+2*g-1
                assert offered <= M+(103+7*H)*d+2*g <= 2*M-14*P
                assert d//(64*H)*H <= d//64
                assert (d//8)-(d//64) >= d//16
                checks += 1
    return checks


if __name__ == "__main__":
    print("two rows, opposite signs, different cuts", two_bits())
    print("clock substitutions", clock())
    print("lost pairs with nonempty difference", loss())
    print("weighted character identities", spread())
    print("size tuples", sizes())
