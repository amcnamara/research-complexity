"""Exact planar certificates and unpadded tree counts. No parent imports."""
from fractions import Fraction as Q


def polynomial(j, i, q):
    # On (u,v)=(1,q) compare the squared selected projection with the
    # requested lower bound after clearing all positive denominators.
    a, b = 2*j, 2*i+1
    return a*a*(a+b*q)**2 - (a*a-1)*(a*a+b*b)*(1+q*q)


def fans():
    cells = 0
    retention = Q(1)
    for j in range(1, 65):
        for i in range(j):
            left, right = Q(i, j), Q(i+1, j)
            # A concave quadratic is bounded below by its endpoint minimum.
            assert polynomial(j, i, 1)+polynomial(j, i, -1) < 2*polynomial(j, i, 0)
            assert min(polynomial(j, i, q) for q in (left, right)) >= 0
            cells += 1
        retention *= 1 - Q(1, 4*j*j)
        assert retention >= Q(2*j+1, 4*j) > Q(1, 2)
    print("slope intervals per orientation, retention levels", cells, j)


def counts():
    sizes = set(range(1, 4097))
    for r in (13, 22, 39, 55, 63, 64, 127, 257):
        sizes.update([2**r-1, 2**r, 2**r+1])
    for m in sorted(sizes):
        levels = (m-1).bit_length()
        width, rows = m, 0
        for j in range(1, levels+1):
            rows += 2*j*(width//2)
            width = (width+1)//2
            assert rows+(2*j+2)*(width-1) <= 4*(m-1)
        assert width == 1 and rows <= 4*(m-1)
        assert 2*m+rows+1 + 1+m <= 7*m-2
        padded = 1 << levels
        original = 2*m+1+sum((2*j+1)*(padded >> j) for j in range(1, levels+1))
        assert original <= 12*m+1
    print("sizes including neighbors of powers of two", len(sizes))


if __name__ == "__main__":
    fans()
    counts()
