"""Rational tests of the projection, the two orders, and the support boundary."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt
from random import Random

def clip(z, m):
    n = len(z)
    assert sum(z) == 1 and min(z)>0
    cap = F(1,m)
    a = F(1)
    for i in sorted(z,reverse=True):
        if i*a <= cap:
            break
        # Recompute the scale from all currently overshooting entries.
        mask = [j for j,x in enumerate(z) if x*a>cap]
        a = (1-len(mask)*cap)/(1-sum(z[j] for j in mask))
    w = [min(a*x,cap) for x in z]
    assert sum(w) == 1 and min(w)>0
    # Linear bound preceding (18) on the worst capped competitor.
    assert sum(sorted((x/y for x,y in zip(z,w)), reverse=True)[:m]) <= m
    return w, a>1

def test_play():
    rng = Random(673)
    clips = steps = plays = 0
    for l in (3,4,7,16):
        for m in (2,3):
            n = l*m
            for mode in ('pure','mixed','tail'):
                p = [F(1,n)]*n
                cnt = [F(0)]*n
                rho = F(1,2)
                # In this abstract example every graph vetoes one exemption.
                # Each label is requested except in the chosen other block.
                # The separate tail test leaves a single coordinate untouched.
                rounds = 8*(l-1).bit_length()
                for j in range(rounds):
                    weights = [sum(p[i:i+m]) for i in range(0,n,m)]
                    order = sorted(range(l),key=weights.__getitem__,reverse=True)
                    veto = order[0]
                    exposure = [F(0)]*l
                    if mode=='pure':
                        exposure[order[1]] = F(1)
                    if mode=='mixed':
                        for i in range(3):
                            exposure[rng.choice(order[1:])] += F(1,3)
                    assert not exposure[veto]
                    q = [1-exposure[i//m] for i in range(n)]
                    if mode=='tail':
                        q[0] = F(0)
                    assert sum(x*y for x,y in zip(q,p)) >= rho
                    cnt = [x+y for x,y in zip(cnt,q)]
                    z = [u*(1-x*F(1,2)) for u,x in zip(p,q)]
                    p,changed = clip([x/sum(z) for x in z],m)
                    steps += 1
                    clips += changed
                assert sum(sorted(cnt)[:m])/(m*rounds) >= rho/4
                plays += 1
            # For a fixed list use the least often forbidden block.
            hist = [0]*l
            for _ in range(rounds):
                hist[rng.randrange(l)] += 1
            assert F(min(hist),rounds) <= F(1,l)
    assert clips>0
    print('adaptive plays, responses, binding rescalings',plays,steps,clips)

def dimensions():
    tests = 0
    for exp in range(80,481,8):
        n = comb(1<<exp,2)
        u0 = 11*n.bit_length()
        for g in (2*u0,3*u0,(4096*u0)**2-1,(4096*u0)**2+1,
                  isqrt(n),n//1024):
            u=max(u0,isqrt(g-1)//4096+1)
            m=max((2**27)*(3*u)**2,1024*g)
            assert m<=n and (g+u)*800<=m and 2*u<=g<=2**24*u*u
            assert (1<<exp) >= 2048*3*u
            if u>u0:
                assert 2**27*(3*u)**2<=288*g
            tests += 1
    print('gap and reserve dimension tests',tests)

def count_gate():
    tested = 0
    for n in range(3,12):
        w = (n+1)//2
        masses = [F(i,n*(n+1)//2) for i in range(n,0,-1)]
        for absent in combinations(range(n),n-w):
            for g in range(1,n-w+1):
                needed = n-w-g+1
                assert n-(w+g)<needed
                chosen = absent[g-1:]
                assert len(chosen) == needed
                assert sum(masses[i] for i in chosen) <= sum(masses[g-1:])
                for m in range(1,n+1):
                    assert sum(i<m for i in chosen)<=max(0,m-g+1)
                    tested += 1
    print('threshold subset and gap controls',tested)

if __name__ == '__main__':
    test_play()
    dimensions()
    count_gate()
