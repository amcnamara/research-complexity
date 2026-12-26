"""Integer score, grid, switch and copy checks for one-NOT advantage."""
from itertools import product
from math import isqrt


def grid():
    cells = trials = 0
    for p in range(2, 10):
        K = 1 << p
        for h in range(2*p+2):
            H = 1 << h
            valid = [w for w in range(1 if H == 1 else 2, H+1, 2)
                     if H//w == K-1]
            assert bool(valid) == (h == 2*p+1)
            cells += 1
        assert valid[0] == 2*(K+1) and H == 2*K*K
        if p > 6:
            continue
        # Direct one-NOT switch. Both the exact grid and short grid
        # are checked at every rank, answer and coin word.
        for H, w, cap in [(2*K*K, 2*(K+1), K-1), (2*K, 2, K)]:
            e = (H-w)//2
            for v, f in product(range(cap+1), range(2)):
                errors = high = 0
                for z in range(H):
                    g = w*v+z >= H
                    odd = w*(v+f)+z
                    y = odd >= 2*H-e or (odd >= H-e and not g)
                    assert y == ((w*v+z) % H + w*f >= H-e)
                    high += g
                    errors += f != y
                    trials += 1
                assert high == w*v and errors == e
    return cells, trials


def empirical():
    seen = 0
    for J in range(1, 40):
        for E in range((J-1)//2+1):
            W = J-2*E
            for V in range(J+1):
                for Y in range(J+1):
                    if E < Y < E+W:
                        continue
                    f = Y > E
                    for j in range(J//W+1):
                        cut = V >= (j+1)*W or (V >= j*W and V+Y >= (j+1)*W+E)
                        assert cut == (2*(V//W)+f >= 2*j+1)
                        seen += 1
    return seen


def varying():
    checked = 0
    for den in range(1, 320):
        for num in range(1, den+1):
            W = den//num
            threshold = 2*(W+1)*(W+2)
            H = 1 << (threshold-1).bit_length()
            w = 2*(H//(2*(W+1)))
            assert (W+1)*w <= H < (W+2)*w
            assert (num*H-den*w)*den <= 2*num*num*H
            assert num*(W+1)-den >= 1
            if den & (den-1) == 0:
                e = den-num
                assert (2*den)//(2*den-2*e) == W
            checked += 1
    return checked


def copies():
    # Around dyadic boundaries take b=64, k=0, target c'=0.
    # gamma=L/N tests the coefficient without real logarithms.
    cases = 0
    b = 64
    for j in range(3, 25):
        for m in range((1 << j)-2, (1 << j)+3):
            for N in (m**b, (m+1)**b-1):
                root = N
                for _ in range(6):
                    root = isqrt(root)
                assert root == m
                L = N.bit_length()-1
                T = (1 << (L-1))//m
                assert T*m+1 <= 1 << L and 8*T*m > N
                small = m.bit_length()-1
                K = 1 << (small-(small.bit_length()-1))
                assert 2*N < L*T*K
                cases += 1
    return cases


if __name__ == '__main__':
    print('tape caps and switch evaluations', grid())
    print('empirical cut comparisons', empirical())
    print('rational thresholds', varying())
    print('copy transfers', copies())
