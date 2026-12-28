"""Exact checks of the opposite draws and the exchangeable deficit bound."""
from fractions import Fraction as Q
from math import perm


def ratio(x, y, length):
    return Q(perm(x, length), perm(y, length))


def weight(x, u, h, j, a, b):
    # Condition on a centres of the chosen colour and b of the other.
    return ratio(x-a, h-a, b) * ratio(u-b, j-b, a)


def compare(limit=40):
    pairs = patterns = signs = changes = zeroes = 0
    for r in range(1, limit+1):
        for i in range(r):
            m = 4*r - 2*i
            for x in range(m+1):
                p = Q(x*(m-x), m*(m-1))
                assert (m-2)*4*p <= m
                pairs += 1
        # Every count law on the 4r names is a mixture of these urns.
        n = 16*r + 2
        h, j = n//2-1, n//2
        target = Q(perm(h, r)*perm(j, r), perm(n-1, 2*r))
        for x in range(4*r+1):
            p = Q(perm(x, r)*perm(4*r-x, r), perm(4*r, 2*r))
            assert p <= 2*target
            for s, y in ((x, h), (4*r-x, j)):
                assert p*Q(s-r, 2*r) <= 6*target*Q(y-r, n-1-2*r) if s >= r else not p
            patterns += 1

    for n in range(8, 63, 2):
        for h in (n//2-1, n//2):
            j = n-1-h
            for r in range(n//8):
                for a in range(r+1):
                    b = r-a
                    for x in range(a+1, n-b):
                        u = n-1-x
                        center = ratio(x, h, a+1)*ratio(u, j, b)
                        orig = weight(x, u, h, j, a, b)
                        removed = ratio(x-a-1, h-a-1, b)*ratio(u-b, j-b, a)
                        new = weight(x, u, h, j, a+1, b)
                        common = ratio(x, h, r)*ratio(u, j, r)
                        adjacent = common*Q(x-r, h-r)
                        assert center * (removed-orig) == common*Q(b*(x-h), (h-a)*(h-r))
                        assert center * (new-removed) == adjacent*Q(u-j, j-r)
                        assert center * new == ratio(x, h, r+1)*ratio(u, j, r+1)
                        if not new and orig:
                            zeroes += 1
                        if x != h and b and common:
                            assert (removed-orig)*(new-removed) <= 0
                            signs += 1
                        changes += 1
    assert signs and zeroes
    return pairs, patterns, changes, signs, zeroes


if __name__ == "__main__":
    print("pair steps, count laws, shifts, opposite signs, zero outputs", *compare())
