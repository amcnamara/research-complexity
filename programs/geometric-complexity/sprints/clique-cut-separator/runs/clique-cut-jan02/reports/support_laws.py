"""Checks for product padding, true-law support menus and the marker."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from controls import block_pairs, table


def patterns(t):
    words = [tuple((i*a + c) % t for i in range(t)) + (a,)
             for a, c in product(range(t), repeat=2)]
    for i, j in combinations(range(t+1), 2):
        assert len({(w[i], w[j]) for w in words}) == t*t
    for u, v in product(words, repeat=2):
        assert sum(x == y for x, y in zip(u, v)) - 1 == t * (u == v)
    return t**4


def empty_subcube(g):
    # Each allowed monomial of degree < g misses a swap.
    full = 2**g - 1
    for mask in range(full):
        assert sum((-1)**(bin(a).count("1")) for a in range(full+1)
                   if a & mask == mask) == 0
    assert sum(int(a == 0)*(-1)**(bin(a).count("1"))
               for a in range(full+1)) == 1
    return full


def labels(t=3, b=4):
    q, g = b*t, t+1
    # A uniform report list conditional on the selected pattern has
    # b options in each cell. Check all pairs of actual cell labels.
    obs = {}
    count = 0
    for u, v in product(range(t), repeat=2):
        pat = [(u*i + v) % t for i in range(t)] + [u]
        for inside in product(range(b), repeat=g):
            y = [b*a+x for a, x in zip(pat, inside)]
            for i, j in combinations(range(g), 2):
                key = i, j, y[i], y[j]
                obs[key] = obs.get(key, 0)+1
            count += 1
    assert len(obs) == comb(g, 2)*q*q
    assert all(n*q*q == count for n in obs.values())
    assert q**g == t**g * b**g
    return count, len(obs)


def cut_tests(t=5, b=4):
    r, q, g = 5, t*b, t+1
    R = r+q*g
    n = 3*(R-r)-1
    B = 3*r*n*(n-1)
    K = B*100*b*R**2*comb(r, 2)*(r-1)*q*q
    assert Q(R-2, n) >= Q(1, b)
    assert B*comb(R, 2)*b < Q(K, 100*comb(r, 2))
    # Verify the old, new and marker fields at whole signed names.
    tie, bad = block_pairs(Q(2)), block_pairs(Q(3, 2))
    arrays = [tie, block_pairs(Q(5, 2))]
    arrays += [tuple(a+(v-a)/2**h for a, v in zip(tie, bad))
               for h in (0, 1, 37, 257, 2048)]
    count = 0
    for x, y, z in arrays:
        scale = lcm(x.denominator, y.denominator, z.denominator)
        h, k = (4*x+10*y)/4, (5*y+9*z)/4
        a, c = Q(R-2, n), Q((R-2)*(R-3), n*(n-1))
        m = K*scale
        for u in (h, k):
            for v in (Q(0), Q(1), Q(1, q)):
                assert (m*u*v+B*a/(3*r)).denominator == 1
        assert (Q(m, q*q)+B*c).denominator == 1
        for (i, j), F in table((x, y, z)).items():
            H, Z = i*h+j*k, comb(i, 2)*x + i*j*y + comb(j, 2)*z
            marked_h = m*H + B*Q(i+j, 3*r) + B
            marked_z = m*Z + B*Q(i+j, 3*r)
            assert m+B-marked_h+marked_z == m*F
            for u in range(8):
                val = 1-(H+u)+Z+u*H+comb(u, 2)
                assert val == F+u*H+Q(u*(u-3), 2)
                if u:
                    assert val >= 0
                count += 1
    return count


if __name__ == "__main__":
    print("Pattern comparisons", sum(patterns(t) for t in (3, 5, 7, 11)))
    print("Lower degree monomials", sum(empty_subcube(i) for i in range(2, 11)))
    print("Sampled masks and pair coordinates", labels())
    print("Designated and extended loss tests", cut_tests())
