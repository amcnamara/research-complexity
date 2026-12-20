"""Exact adaptive suffix and path-variance controls."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def terminal(words, bit):
    ans = {}
    for response in product((0, 1), repeat=len(words)):
        value = Q(1)
        for w in {w for x, w in words}:
            value *= sum(prod(Q(9 if y == (h ^ (x*bit)) else 1, 10)
                              for (x, a), y in zip(words, response) if w == a)
                         for h in (0, 1))/2
        ans[response] = value
    assert sum(ans.values()) == 1
    return ans


def adaptive():
    # Active originals 0000 and 0100. A shallow repeat at length one
    # then chooses the deepest original-one prefix matching its answer.
    collision = variation = Q(0)
    for first in range(8):
        length = max(2, 4-(first ^ 4).bit_length())
        width = 2**(4-length)
        futures = [b for b in range(16) if b//width == 4//width]
        assert len(futures) == width
        for second in futures:
            words = [(0, 0), (1, 4), (0, first), (1, second)]
            p, q = [terminal(words, bit) for bit in (0, 1)]
            tv = sum(abs(p[key]-q[key]) for key in p)/2
            hit = first in (4, second)
            assert (tv > 0) == hit
            collision += Q(hit, 8*width)
            variation += tv/(8*width)
    assert 0 < variation <= collision
    return variation, collision


def path(k):
    rows = [Q(1, 2), Q(0), Q(1, 2**100), Q(1), Q(3, 5), Q(1, 8), Q(1, 3)]
    moment = Q(0)
    for w in product((0, 1), repeat=3):
        addr = 0
        term = Q(1)
        for bit in w:
            p = rows[addr] if bit else 1-rows[addr]
            if not p:
                term = 0
                break
            term *= sum(comb(k, j)*p**j*(1-p)**(k-j)*Q(j, k)**2
                        for j in range(k+1))/p
            addr = 2*addr+1+bit
        moment += term
    assert 1 <= moment <= (1+Q(1, k))**3


if __name__ == "__main__":
    print("adaptive TV and cross collision", adaptive())
    for k in (1, 2, 5, 10, 20):
        path(k)
    for n in range(32, 2049, 4):
        universe = 2**n
        split = (2**(n//2)//n**2).bit_length()-1
        assert 0 < split < n
        assert 2**split*n*n <= 2**(n//2) < 2**(split+1)*n*n
    print("5 path moments and 505 splits")
