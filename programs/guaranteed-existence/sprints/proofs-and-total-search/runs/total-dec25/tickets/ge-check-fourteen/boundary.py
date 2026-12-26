"""Exact boundary tests for the count chain. No latent assignments are
needed for these scalar calculations. All layer coordinates are Boolean.
"""
from fractions import Fraction as F
from math import comb, factorial, prod


def falling(a, j):
    return prod(a-i for i in range(j))


def links(n):
    # Try to change a scalar multiplier in the telescoping identity.
    # The coefficient on each independent layer total forces the next one.
    coeff = [1]
    for _ in range(n):
        coeff.append(2*coeff[-1])
    assert coeff[0]*(n+1) + n*sum(coeff[:-1]) - n*coeff[-1] == 1
    assert coeff[-1] == 2**n

    # In each copied list, force s ports active. Some activities occur twice
    # and some are shared with additional tests. Start with both copies
    # of as many of the same activities as possible.
    tests = 0
    for layer in range(1, n+1):
        c = n+F(1, 2**layer)
        H = 2*c
        assert H == n+(n+F(1, 2**(layer-1)))
        for s in range(n+1):
            both = s//2
            used = set(range(both)) | set(range(2*n, 2*n+both))
            if s % 2:
                used.add(both)
            assert len(used) == s
            for neg in {0, (n-s)//2, n-s}:
                pos = set(v % (2*n) for v in used)
                pos.update(range(len(pos), len(pos)+(n-s-neg)))
                absent = set(range(2*n-neg, 2*n))
                assert not pos & absent
                fresh = (c-len(pos))/(2*n-len(pos)-len(absent))
                summands = [1 if j % (2*n) in pos else
                            0 if j % (2*n) in absent else fresh
                            for j in range(4*n) if j not in used]
                assert sum(summands)/(H-s) == 1
                tests += 1
    assert (H-1)/(H-2) > 1  # incorrect charge for two ports sharing a bit
    print(n, "layer and copy tests", tests, "final multiplier", coeff[-1])


def discrepancy(n):
    delta = F(1, 2**n)
    H = n+delta
    tests = 0
    negative = 0
    for s in range(n+1):
        left = n-s
        num = [falling(left, j) for j in range(left+1)]
        den = [falling(H-s, j) for j in range(left+1)]
        for d in range(1, left+1):
            # Inclusion-exclusion on d distinguished active ports,
            # counting every injection into the unused opposite slots.
            direct = sum((-1)**j * comb(d, j) * F(num[j]) / den[j]
                         for j in range(d+1))
            assert direct == falling(delta, d) / den[d]
            assert abs(direct)*d <= delta
            negative += direct < 0
            tests += 1
        # s terminal edges and no extra activities. A further unused
        # terminal left port is active with the following exact ratio.
        extra = (H-s)/(2*n-s)
        residual = extra*(1-F(left)/(H-s))
        assert 0 < residual <= delta
        if s == n:
            assert delta/(H-s) == 1 and residual == delta/n
    assert 1+delta*(2**n-1) < 2
    print(n, "unmatched sets by s,d", tests, "negative", negative,
          "full rank relative residual", residual)


if __name__ == "__main__":
    for size in (2, 3, 8, 32, 33):
        links(size)
        discrepancy(size)
