"""Exact type-slice budgets and a conditioning-induced message leak."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb
from functools import cache


@cache
def short(a,k):
    h = min(a,(5*k+3)//4)
    assert k <= h and 4*h <= 5*k+4
    assert comb(a,k)**8 <= ((a+1)*comb(h,k))**8 * (1 << (5*a))
    return h


@cache
def long(b,u):
    # Each slice has the indicated ideal mass. Conditional on that
    # count, one uniform proposal succeeds with the binomial ratio.
    for j in range(u+1):
        ideal = F(comb(u,j)*3**j,4**u)
        proposal = F(comb(b,j)*2**(b-j),3**b)
        valid = F(comb(u,j),comb(b,j))
        likelihood = F(3,2)**(b-u)*F(9,4)**j*F(3,8)**(u-j)
        assert valid*proposal*likelihood==ideal
        # Six is the multiplicative change per extra success.
        above = max(0,4*j-3*u)
        assert likelihood**8 <= 2**(5*b+6*above)
        assert valid*likelihood >= ideal
    return u+1


def splits():
    assert 63**20 > 2**119
    assert (4*50)**4 < 27**4*5**5 and 77**8 < 2**5*50**8
    count = cases = 0
    for n in range(1,65):
        l = n//2
        cap = next(t for t in range(n+1) if t**3 >= n*n)
        for a in range(n+1):
            b = n-a
            for k in range(max(0,l-b),min(a,l)+1):
                h = short(a,k)
                u = l-k
                cases += long(b,u)
                top = min(u,3*u//4+cap)
                assert n+96*h+160*top <= 61*n+96+160*cap
                count += 1
    for n in (257,1024,4097):
        l = n//2
        for a in (0,1,l-1,l,l+1,n-1,n):
            b = n-a
            for k in (max(0,l-b),min(a,l)):
                short(a,k)
                u = l-k
                for j in {0,u,u//2,3*u//4}:
                    # Cross-multiplied exact rejection identity at extreme splits.
                    assert (2**(b-j)*3**(b-u)*9**j*3**(u-j)*4**u
                            == 3**b*2**(b-u)*4**j*8**(u-j)*3**j)
    print("all splits and counts through n=64",count,cases)


def leak(n):
    # Constant-zero target. Bob reveals differences of S from S0.
    # Alice's fair private bit M is retained in the overlap iff M=S0.
    # Before retention either bit works as a private draw. On retention
    # each S_i determines M given just Bob's first message.
    bare = defaultdict(set)
    mixed = defaultdict(set)
    for selected in combinations(range(n),n//2):
        s = tuple(int(i in selected) for i in range(n))
        t = tuple(x^s[0] for x in s)
        for m in range(2):
            if m==s[0]:
                bare[t].add(m)
                for i in range(n):
                    mixed[t,i,s[i+1:]].add(m)
    assert all(len(tapes)==2 for tapes in bare.values())
    assert all(len(tapes)==(1+(i==n-1)) for (_,i,_),tapes in mixed.items())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    splits()
    for n in range(2,15,2):
        leak(n)
    print("overlap leak controls through n=14")
