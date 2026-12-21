"""Exact controls for hybrid entropy downlink. Run with python3.13 -B."""
from fractions import Fraction as F
from itertools import product
from math import prod


def rounding():
    cases = 0
    for d in range(1, 6):
        p = [F(i+1, (d+1)*(d+2)//2) for i in range(d+1)]
        for flip in (-1, 1):
            # Includes bin endpoints, maxima, and nonsymmetric residuals.
            c = [F(flip), F(-flip)] + [F(i-2, d+1) for i in range(2, d+1)]
            M = sum(x*y for x, y in zip(c, p))
            for h in range(4*d):
                K = 2**(h//d)
                L = F(2, K)
                q = [F(0)]
                for ci in c[1:]:
                    j = min(K-1, (ci-c[0]+2)//(2*L))
                    q.append((2*j+1)*L-2)
                e = [ci-c[0]-qi for ci, qi in zip(c, q)]
                assert max(map(abs, e)) <= L
                public = [qi/16 for qi in q]
                mean = sum(x*y for x, y in zip(p, public))
                hat = var2 = weight = F(0)
                for z in product((-1, 1), repeat=d):
                    prob = prod((1+zi*ei/L)/2 for zi, ei in zip(z, e[1:]))
                    priv = [F(0)] + [F(zi, 8) for zi in z]
                    for y in (-1, 1):
                        for vec in (public, priv):
                            probs = [(1+y*v)/2 for v in vec]
                            assert 7*max(probs) <= 9*min(probs)
                        mass = prob * sum(pi*xi for pi, xi in zip(p, probs))
                        weight += mass
                        hat += mass*8*L*y
                        var2 += mass*(8*L*y)**2
                        cases += 1
                assert weight == 1 and var2 == 64*L*L
                assert c[0]+16*mean+hat == M
    return cases


def pathwise():
    # Three users, one public bit before each of the last two replies.
    # Reference row is a fair sign, other row means are v_i.
    menu = ('', '0', '1', '00', '01', '10', '11')
    caps = (0, 1, 2, 4, 6)
    directions = list(product((-40, -5, 0, 11, 32), repeat=2))
    checks = active = 0
    for a, b in product((0, 1), repeat=2):
        for x, y in directions:
            C = []
            for t, prefix in enumerate((0, a, 2*a+b)):
                row = {}
                for j, w in enumerate(menu):
                    v = F((j+prefix+t) % 3 - 1, 8)
                    u = F((2*j+prefix+t+1) % 5 - 2, 16)
                    row[w] = (x*v+y*u)**2
                C.append(row)
            R = [max(val/8-2*len(w) for w, val in row.items()) for row in C]
            assert min(R) >= 0
            z = x*x+y*y
            H = [z + sum(row[''] for row in C)/3]*len(caps)
            for words in product(menu, repeat=3):
                cost = sum(map(len, words))
                val = z + sum(row[w] for row, w in zip(C, words))/3
                assert val <= z + 8*(sum(R)+2*cost)/3
                for j, cap in enumerate(caps):
                    if cost <= cap:
                        H[j] = max(H[j], val)
                checks += 1
            assert H == sorted(H)
            active += H[-1] > H[0]
    assert active and checks == 34300
    return checks, active


def budget():
    for k in range(2, 257):
        d = 2**(k*k)
        n = 40*d**2
        h, B = d*k, n*d//(4**k)
        assert B//d == n//(4**k)
        assert d == 2**(2*(h//d))*(B//n)
        assert h*k == d*(d.bit_length()-1)
        assert B*4**k == n*d
    return 255


if __name__ == '__main__':
    print("private sign and reply pairs", rounding())
    print("private paths and strict support gains", pathwise())
    print("dyadic budget identities", budget())
