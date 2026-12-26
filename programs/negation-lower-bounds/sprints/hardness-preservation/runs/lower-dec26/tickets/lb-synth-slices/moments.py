"""Check the overlap count and distinguish the two live-set laws."""
from itertools import combinations
from math import comb
from fractions import Fraction


def moment_test(n=8):
    trials = 0
    for family in [list(range(1 << n)),
                   [x for x in range(1 << n) if x.bit_count() == 3],
                   [21, 84, 81, 13, 14, 170, 4, 15, 65, 17, 17]]:
        freq = [sum((x & j) == j for x in family) for j in range(1 << n)]
        by_size = [[j for j in range(1 << n) if j.bit_count() == s]
                   for s in range(n+1)]
        for T in range(1, 1 << n):
            k = T.bit_count()
            overlaps = [(x & T).bit_count() for x in family]
            for s in range(1, k+1):
                inc = [freq[j] for j in by_size[s] if T & j == j]
                assert len(inc) == comb(k, s)
                assert sum(inc) == sum(comb(o, s) for o in overlaps)
                for threshold in range(s, k+1):
                    tail = sum(o >= threshold for o in overlaps)
                    assert tail*comb(threshold, s) <= sum(inc) <= max(inc)*comb(k, s)
                    trials += 1
    return trials


def masks():
    # Prime 257, k=8, degree below two. Include constant polynomials in
    # the mask law, as an invalid image can still be sampled.
    m, k, c = 257, 8, 2
    assert all(m % i for i in range(2, 17))
    pair = [0]*(m*m)
    marg = [0]*m
    fixed = set(range(1, 9))
    j = 6
    hit = 0
    for slope in range(m):
        for offset in range(m):
            T = sorted({(offset+i*slope) % m for i in range(1, k+1)})
            for i in T:
                marg[i] += 1
            for u, v in combinations(T, 2):
                pair[u*m+v] += 1
            hit += set(range(1, j+1)) <= fixed & set(T)
    assert max(marg) <= k*m and max(pair) <= k*k
    # Adding an arbitrary independent reservoir never decreases hit.
    q = Fraction(3*k, m)
    assert Fraction(hit, m**c) > q**j
    return max(marg), max(pair), hit


def scale():
    # Integer checks on ratios only. m need not be prime for these.
    out = []
    for exponent in (64, 96, 128, 192):
        m = 1 << exponent
        k = 1 << (exponent//2)
        c = k//(4*exponent)
        # For any fixed 3c coordinates in one planted injective image,
        # q^(3c) < m^(-c) follows by taking the c-th root.
        assert (3*k)**3 < m**2
        # Check the overlap bound with xi=1/8 and s=3c.
        assert 3*c <= k//16
        assert (48*k)**3 < m**2
        out.append(exponent)
    return out


if __name__ == "__main__":
    print("moment inequalities", moment_test())
    print("max single, max pair, fixed six", masks())
    print("ratio exponents", scale())
