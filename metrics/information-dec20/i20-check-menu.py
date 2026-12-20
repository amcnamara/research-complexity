"""Menu review. Exact scale selection at 8193 blocks and logarithmic loss."""
from fractions import Fraction as F
from math import comb
from itertools import product


def star():
    # Weights 3/16 and 1/16 per even and odd word.  Fair bit in each block.
    # Natural log star potential A*x_0*sum(x_j), x_j = one bit in ±1 notation.
    N = 8192
    r = N+1
    A = 10**6
    B = 81*A
    # Center so log target minus star is (ln 3)/2 times the sum of parities
    # minus the star potential. The first term is strictly below r.
    assert 80*A+r < B < 82*A-r
    def near(q):
        return F(sum(comb(N, (N+k)//2) for k in range(-q,q+1,2)), 2**N)
    alpha = near(80)
    assert F(1,2) < alpha < F(3,4)
    V = 128
    H = 16*V / alpha**2
    assert 1 < H < N
    scale = 8*A*alpha
    def oscillations(a):
        return N*min(1,F(4*A,a))**2
    assert oscillations(32) > H and scale > 4*A and oscillations(scale) == H
    assert oscillations(scale-1) > H > oscillations(scale+1)
    # All leaf fields have one neighbor. Hub G < scale iff absolute sum <= 2.
    assert 2 < scale/(2*A) < 4
    bad = near(2)
    assert bad <= alpha/2
    print("star interval", round(float(alpha),8), "scale", round(float(scale),5),
          "inactive hub", round(float(bad),8))


def mixture():
    # Exact mixture of point masses, hence log cost zero.
    # Even every maximum-density winner has likelihood below -log(4).
    for n in [1,2,4,8,64]:
        K = 8**n
        low, high = F(1,16)**n, F(3,16)**n
        assert high < F(1,4) and high**2 <= F(1,K)
        # Fraction of target below 1/(4K) among atom density winners.
        dropped = sum(comb(n,i)*4**n*3**i*low for i in range(n+1)
                      if 3**i*low < F(1,4*K))
        assert dropped <= F(1,4)
        # Split each component into identical copies with weights 0, 1/99, 98/99.
        # The first raw-density maximizer now has posterior mass zero.
        copies = [F(0),F(1,99),F(98,99)]
        assert sum(copies) == 1 and copies[0] == 0 and max(copies) > 0
    print("five exact zero-support menus, constant lower cutoff fails")


def secants():
    B = 10000
    def clip(x):
        return F(B*x,B+abs(x))
    coords = [0] + [s*t for s,t in product([-1,1],[1,2,4,7,10**4,10**6,10**40])]
    count = 0
    for x,y in product(coords, repeat=2):
        dist = abs(x-y)
        if not dist:
            continue
        ratio = ((clip(y)-clip(x))/(y-x))/F(B,B+abs(x))**2
        assert F(B,B+dist) <= ratio <= F(B+dist,B)**2
        count += 1
    print(count, "ordered secant bounds")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    star()
    mixture()
    secants()
