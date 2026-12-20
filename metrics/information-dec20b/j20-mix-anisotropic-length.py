"""Exact two-scale slice masses and finite-label empirical averaging."""
from fractions import Fraction as F
from math import comb
from itertools import product


def passes(x, y, sq):
    # |x + y sqrt(sq)| <= 1, using sign-aware squaring.
    if y < 0:
        x, y = -x, -y
    return x <= 1 and sq*y*y <= (1-x)**2 and (x >= -1 or sq*y*y >= (1+x)**2)


def masses(m, strong):
    k = m.bit_length()-1
    n = m-strong
    sq = (4*k+F(1, k*k)-strong)/n
    counts = [(2*j-n, comb(n, j)) for j in range(n+1)]
    by_slice = {x: sum(c for y, c in counts if passes(x, y, sq))
                for x in range(-strong, strong+1, 2)}
    assert all(by_slice[x] == by_slice[-x] for x in by_slice)
    good = sum(comb(strong, j)*by_slice[2*j-strong] for j in range(strong+1))
    central = comb(strong, strong//2)
    assert good >= central*comb(n, n//2)
    if strong == 4*k:
        error = good+central*2**n-2*central*by_slice[0]
        assert error*k*k <= 2**m
        assert by_slice[0] <= 2**n
    for alpha in (F(1, 100), F(1, 3), F(9, 10)):
        lost = sum(comb(strong, j)*c for j, c in enumerate(by_slice.values())
                   if c*2**(strong+1) < alpha*good)
        assert 2*lost <= alpha*good
    return len(by_slice)


def empirical():
    # Uniform empirical approximation for Bernoulli channels with rare labels.
    checks = 0
    for p in (F(1, 4096), F(1, 11), F(1, 2)):
        for a, b, size, cap in product((F(0), F(2, 3), F(1)),
                                       (F(0), F(1, 5), F(1)), (2, 5, 9), (1, 4, 16)):
            q = p*a+(1-p)*b
            avg = sum(comb(size, j)*p**j*(1-p)**(size-j) *
                      abs((j*a+(size-j)*b)/size-q) for j in range(size+1))
            tail = sum(w*c for w, u in ((p, a), (1-p, b))
                       for c, v in ((u, q), (1-u, 1-q)) if c > cap*v)
            assert 4*size*max(0, avg-tail)**2 <= cap
            checks += 1
    return checks


if __name__ == "__main__":
    cells = 0
    for m in (32, 64, 128, 256, 512, 1024):
        k = m.bit_length()-1
        cells += masses(m, 2*k) + masses(m, 4*k)
    print("strong sums", cells, "empirical tests", empirical())
