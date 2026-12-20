"""Exact controls for the announced-pair public lottery counterexample."""
from fractions import Fraction as F
from itertools import product

D = F(3, 5), F(309, 400)
S = F(7, 10), F(341, 400)
W = 59, 120
L = 2000
E = F(13, 100)
C = F(2374, 2387)
U, V = F(499, 500), F(1, 25)
LEFT = ((C, 1),)
RIGHT = ((1, C),)
LOTTERY = ((U+V, U-V), (U-V, U+V))
A, B = [s*w for s, w in zip(S, W)]
K = F(177, 10)
H = A*B/(A+B)
CAP = F(159, 1000)


def weights(delta):
    p = (B+delta)/(A+B)
    assert 0 <= p <= 1
    a, b = p*A, (1-p)*B
    assert a-b == delta
    return a, b


def row(x, y):
    return x*y, (1-x)*y, x*(1-y), (1-x)*(1-y)


def main():
    assert all(s*s == d*d+E for d, s in zip(D, S))
    assert C*S[0]*S[1] == D[0]*D[1]+E
    assert all((1-s)*w == K for s, w in zip(S, W))
    assert H == F(422499, 14360)
    lower = L*(K+H*(1-C))-1
    assert lower > 35719
    print("Single lower bound", lower, "bits/site")
    failures = 0
    for branches in (LEFT, RIGHT, LOTTERY):
        for i, j in product(range(2), repeat=2):
            target = row(D[i], D[j])
            laws = []
            for rates in branches:
                x, y = rates[i]*S[i], rates[j]*S[j]
                assert D[i] <= x <= 1 and D[j] <= y <= 1
                law = row(x, y)
                assert sum(law) == 1 and min(law) >= 0
                assert all(h <= t for h, t in zip(law[1:], target[1:]))
                if i != j:
                    assert target[1]-law[1] > F(3, 1000)
                failures += law[0]-target[0] > E
                laws.append(law)
            error = [sum(v, F(0))/len(laws)-t
                     for v, t in zip(zip(*laws), target)]
            assert sum(map(abs, error))/2 == error[0] <= E
            print(branches, (i, j), "TV", error[0])
    assert failures == 2
    assert U*U > C  # Independent sitewise mixture violates the mixed-class test.
    print("Independent cross TV", S[0]*S[1]*U*U-D[0]*D[1])
    edge = F(4, 5)
    # Piecewise affine costs. Each closed interval includes both endpoints.
    for lo, hi, branches in [(-B, -edge, LEFT), (-edge, edge, LOTTERY),
                             (edge, A, RIGHT)]:
        for d in lo, hi:
            a, b = weights(d)
            for x, y in branches:
                assert a*(1-x)+b*(1-y) <= CAP
    assert L*(K+CAP) == 35718
    print("Upper with one extra class bit", L*(K+CAP)+1)


if __name__ == "__main__":
    main()
