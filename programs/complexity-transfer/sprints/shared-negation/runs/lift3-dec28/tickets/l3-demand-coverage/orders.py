"""Capacity and complement counts for both test orientations."""
from math import log2


def entropy(p):
    return -p*log2(p) - (1-p)*log2(1-p)


def capacities():
    assert 27*(1-entropy(2/27)) > 16.7
    layers = powers = 0
    for e in (16, 17, 24, 32, 48, 64, 96, 128, 256, 512, 1024, 4096):
        for P in (1 << e, (1 << e)+16):
            M, K = 16*P, 15*P
            for g in {16, max(e//2, 16), e}:
                for R, w, b in ((M+2*g, M, g), (M+1-2*g, M-g+1, 4*g)):
                    assert 2*M-2*P >= 27*P
                    assert R-w+b == 3*g
                    assert 55*P < 4*(w-2*P) and w+g-1 >= w
                    assert R-K <= P+3*g
                    for H in (1, e, e**2):
                        d = P//(128*(H+1))
                        r = e*e+H
                        a = P//(256*r)
                        if a < 64*r or d < 128*H:
                            continue
                        n = r*a
                        spare1 = w-b-K-4*d-1
                        spare2 = w-b-K-2*n-2*a-r
                        assert min(spare1, spare2) > 0
                        assert 9*n+2*a+r+1 <= R-K
                        assert K+4*d+2+spare1 <= R
                        assert K+2*n+2*a+r+1+spare2 <= R
                        assert K+(64+2*(2*H+10)+3*H+11+8)*d+spare1+b+g-1 <= 18*P
                        assert K+21*n+4*a+spare2+b+g-1 <= 18*P
                        powers += 1
                for delta in range(g):
                    for change in (0, delta):
                        for hit in (0, 1):
                            R, w, b = M+1-2*g, M-g+1, 4*g
                            rank = w+delta-b-change
                            actual = R-rank-1+hit
                            assert g <= actual == 3*g-1-delta+change+hit <= 7*g
                            assert M <= 2*M-w-delta < M+g
                            layers += 1
    return powers, layers


if __name__ == "__main__":
    print("orientation budgets, complemented nullities", capacities())
