"""Exact finite checks on paired selection, score errors and lengths."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def scores(c, T, W, D):
    return max(D-W/3, 0), max(2*W/3-D, 0)+max(c-W-T, 0)


def calibration():
    tests = 0
    for den in (6, 12):
        for j, k in product(range(den+1), repeat=2):
            w, t = F(j, den), F(k, den)
            if w+t > 1:
                continue
            for c in (F(1, 6), F(1, 3), F(1, 2)):
                gap = c-t
                for p in (F(0), F(1, 3), F(2, 3), F(1)):
                    for e in (F(0), F(1, 36)):
                        for a, b, d in product((-e, e), repeat=3):
                            yes, no = scores(c, t+a, w+b, w*p+d)
                            if p <= F(1, 3):
                                assert yes <= 2*e and no >= gap/3-2*e
                            elif c <= w+t+e:
                                assert no <= 5*e and yes >= gap/3-2*e
                            tests += 1
    return tests


def shells():
    # Use actual residues of r, including nondivisibility of N by J.
    n, J = 64, 6
    groups = [[i for i in range(n) if (n+i) % J == g] for g in range(J)]
    flags = [sum(1 << i for i in group) for group in groups]
    assert min(map(len, groups)) == 10
    for group in groups:
        law = Counter(group[j % len(group)] for j in range(n))
        assert max(law.values()) <= 4*J
    total = 0
    worst = [F(0), F(0)]
    for same, spike, high in product((False, True), range(n), (0, 1)):
        g = (n+spike) % J
        group = groups[g]
        bit = 1 << spike
        others = flags[g] ^ bit
        hist = Counter()
        # Common choice j in [0,N), projected to each group by reduction.
        # In the second case two independent fair first bits suffice.
        for x in range(4 if same else n):
            if same:
                u, v = x & 1, x >> 1
                base = (((1 << n)-1) ^ flags[g]) if u and v else 0
            else:
                # Independent group bits. Transform the partner by flipping bit g.
                u = (x >> g) & 1
                v = 1-u
                base = 0
            for j in range(n):
                chosen = group[j % len(group)]
                partner = high if chosen == spike else v
                actual = (others if u else 0) | (bit if high else 0)
                hist[base | (actual if partner else 0)] += 1
        mass = sum(hist.values())
        t = F(sum(freq for mask, freq in hist.items() if mask.bit_count() > 1), mass)
        w = F(hist[bit], mass)
        q = F(sum(freq for mask, freq in hist.items() if mask & bit), mass)
        c = F(1, 3) if same else F(1, 6)
        assert t < c and q <= w+t
        assert not high or w+t >= F(1, 2)
        yes, no = scores(c, t, w, w*high)
        assert (yes > no) == high
        assert abs(yes-no) >= (c-t)/3
        worst[same] = max(t, worst[same])
        total += 1
    return total, list(map(str, worst))


def power_sum():
    # Exact convexity and row/column load test for nonuniform round-robin choices.
    checks = 0
    for J in range(2, 9):
        n = 1 << J
        groups = [[i for i in range(n) if (n+i) % J == g] for g in range(J)]
        for degree in (1, 2, 3, 4):
            errs = [F((3*i+5) % 7, 16) for i in range(n)]
            right = sum(x**degree for x in errs)
            left = 0
            for group in groups:
                partner = sum(errs[group[j % len(group)]] for j in range(n))/n
                left += sum((errs[i]+partner)**degree for i in group)
            assert left <= 3*2**(degree-1)*right
            checks += 1
    return checks


def timing():
    tests = 0
    for J in range(2, 30):
        n = 1 << J
        for d in (1, 3, 5, 17):
            tail = F(sum(comb(d, j)*2**j for j in range(d//2+1, d+1)), 3**d)
            assert tail >= F(2, 3)
            for k in (1, 2, 8, 31):
                B, C = (1 << (4*s-1).bit_length() for s in (d, k))
                if B**2 > 4*n or C**2 > 16*n:
                    continue
                assert 2*n+8*n <= 16*n
                for t in {0, n//2, n-1}:
                    m = 64*n+t
                    assert 32*n+2*n < m
                    assert 16*(1 << m.bit_length()) == 2048*n
                    assert 16*(m+1) <= 2048*n
                    assert 3*m < 195*n
                    tests += 1
    return tests


if __name__ == "__main__":
    print("perturbed scores", calibration())
    print("placements, max overflow for transformed and identical halves", *shells())
    print("power loads, deadlines", power_sum(), timing())
