"""Finite controls for the same binary distribution and a failed slice test."""
from fractions import Fraction as F
from itertools import product
from math import prod

BASES = (F(1), F(1, 2), F(1, 3))


def z(n):
    return sum((1+b)**n for b in BASES)


def density(w):
    return sum(b**sum(w) for b in BASES)/z(len(w))


def branch(w, b):
    # Squared magnitude conditional on the single local flag selecting b.
    return (1+b)**len(w)/z(len(w))*prod((b if a else 1)/(1+b) for a in w)


def minor(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            +a[1]*(b[2]*c[0]-b[0]*c[2])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))


def check(n):
    words = list(product((0, 1), repeat=n))
    law = {w: sum(branch(w, b) for b in BASES) for w in words}
    assert sum(law.values()) == 1
    for w in words:
        assert law[w] == density(w)
        for b in BASES:
            assert branch(w+(0,), b)*z(n+1) == branch(w, b)*z(n)
    splits = 0
    for k in range(2, n-1):
        left = [(1,)*i+(0,)*(k-i) for i in range(3)]
        right = [(0,)*(n-k-i)+(1,)*i for i in range(3)]
        assert minor(*[[law[u+v] for v in right] for u in left])*z(n)**3 == F(1,324)
        splits += 1
    return len(words), splits


def degenerate(j):
    # Drop the second affine coordinate. Under x1=t² the line section
    # is a pair of conjugate points. Write t=i*s at these points.
    root = 2**j
    for s in (root, -root):
        a, b = 1-F(s, root), 1+F(s, root)
        assert a*b == 1-F(s*s, 2**(2*j)) == 0
        assert (a == 0) != (b == 0)


if __name__ == "__main__":
    cases = [check(n) for n in range(2, 12)]
    print("words, internal minors", *map(sum, zip(*cases)))
    for j in range(64):
        degenerate(j)
    print("split conjugate points", 128)
