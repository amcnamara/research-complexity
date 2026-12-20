"""Finite controls for the one-component overlap test. Standard library only."""
from fractions import Fraction as F
from itertools import product
from math import comb


def factor(cap, k):
    p = 1 / cap
    return sum(comb(k, i) * p**i * (1-p)**(k-i) * min(1, cap*i/k)
               for i in range(k+1))


def grid():
    for i in range(5):
        for j in range(5-i):
            yield (F(i, 4), F(j, 4), F(4-i-j, 4))


def test():
    scalar = mixtures = null = equal = 0
    for cap in map(F, (1, 2, '5/2', 4, 13)):
        for k in range(1, 8):
            c = factor(cap, k)
            assert 4*k*(1-c)**2 <= cap-1
            for p, q, r in grid():
                # Scalar law on 0, cap/3, cap with arbitrary mean.
                m = cap * (q/3 + r)
                value = sum(comb(k,i)*comb(k-i,j)*p**(k-i-j)*q**i*r**j
                            * min(1, cap*(F(i,3)+j)/k)
                            for i in range(k+1) for j in range(k+1-i))
                assert value >= c * min(1, m)
                scalar += 1
                equal += value == c*min(1,m) and m > 0
        for weights in grid():
            penalty = sum(w*max(0,1-cap*w) for w in weights)
            assert penalty <= 3/(4*cap)
            for target in grid():
                null += 0 in target
                for rows in (tuple(grid())[::5], ((1,0,0),(0,1,0),(0,0,1)),
                             ((0,1,0),(0,1,0),(F(1,2),0,F(1,2)))):
                    loss = 0
                    for t, vals in zip(target, zip(*rows)):
                        mass = sum(w*v for w,v in zip(weights,vals))
                        clipped = sum(w*min(v,cap*t) for w,v in zip(weights,vals))
                        loss += min(t,mass) - min(t,clipped)
                    assert 0 <= loss <= penalty
                    mixtures += 1
    # For k=2 and B=2 the clipped optimal hull may reweight the atoms.
    # Point masses against P=(1/4,3/4) have clipped lengths (1/2,1).
    # Maximize min(1/4,w/2)+min(3/4,1-w) at w=1/4, obtaining 7/8.
    assert max(min(F(1,4), F(i,32))+min(F(3,4), 1-F(i,16))
               for i in range(17)) == F(7,8)
    print(scalar, 'binomial controls,', equal, 'positive equalities,',
          mixtures, 'mixtures,', null, 'weight-target pairs with zeros')


if __name__ == '__main__':
    test()
