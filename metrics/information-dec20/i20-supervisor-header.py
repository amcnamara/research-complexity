"""The two demand fractions need not be known to implement the selector."""
from fractions import Fraction as Q
from math import lcm


def direct_cost_below(a, g, cap):
    # Clear the logarithms by raising the inverse-proposal product to a power.
    k = lcm(2*a.denominator, 2*g.denominator, cap.denominator)
    factors = ((a, Q(4)), (1-a, Q(7, 4)), (g, Q(4, 3)), (1-g, Q(7, 3)))
    ratio = Q(1)
    for w, v in factors:
        power = k*w/2
        assert power.denominator == 1
        ratio *= v**int(power)
    assert ratio < 2**int(k*cap)


def run():
    for a, g in ((Q(0), Q(5, 32)), (Q(0), Q(1)), (Q(9, 16), Q(1))):
        direct_cost_below(a, g, Q(952, 1000))
    count = 0
    for n in range(2, 101):
        l = n//2
        for x in range(l+1):
            for y in range(n-l+1):
                a, g = Q(x, l), Q(y, n-l)
                d = 6*g-9*a
                mark = Q(128*(l-x)+416*x+415*(n-l-y)+223*y, 512*n)
                limit = Q(1, 2)+(Q(31, 32)-d)/32
                assert abs(mark-limit) <= Q(1, 2*n)
                if d <= 1:
                    assert 2+(100000*a+101800*(1-a)+1200*g)/2 <= 51002
                if d < Q(15, 16):
                    assert limit >= Q(513, 1024)
                elif d > 1:
                    assert 1-limit >= Q(513, 1024)
                count += 1
    print(count, "joint types, three direct-price corners passed")


if __name__ == "__main__":
    run()
