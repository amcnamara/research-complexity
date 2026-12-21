"""Independent exact occupancy controls and nonstationary alphabet splits."""
from fractions import Fraction as F
from math import comb, factorial


def cover(h, n, t):
    law = [F(1)] + [F(0)]*h
    for _ in range(n):
        for j in reversed(range(h)):
            x = law[j]*(h-j)*t
            law[j+1] += x
            law[j] -= x
        assert sum(law) == 1 and min(law) >= 0
    return law[-1]


def mass(h, t, n, k, side, noise):
    p = [j*t*(1-noise)+noise/2 for j in range(h+1)]
    return sum(comb(h,j)*p[j]**k*(1-p[j])**(n-k)
               for j in range(side,h+1,2))/2**(h-1)


def check(h, t, n):
    covered = cover(h,n,t)
    delta = [mass(h,t,n,k,0,F(0))-mass(h,t,n,k,1,F(0)) for k in range(n+1)]
    tv = sum(comb(n,k)*abs(delta[k]) for k in range(n+1))/2
    assert delta[0] == covered/2**(h-1)
    assert delta[0] <= tv <= covered
    if n<h:
        assert tv == 0
    if n==h:
        assert tv == factorial(h)*t**h == covered
    if n>=2*h:
        assert h*n*t<=F(1,2)
        assert delta[0] >= (n*t)**h/4**h
    data = [[mass(h,t,n,k,i,F(1,100)) for k in range(n+1)] for i in range(2)]
    chi = sum(comb(n,k)*(a-b)**2/b for k,(a,b) in enumerate(zip(*data)))
    assert chi <= 4*200**n*covered**2
    assert chi <= 4*200**n*(n*t)**(2*h)


def split(n, t, copies):
    # Initial state waits for a jump then emits ones forever.
    # Reference emits zeros forever. Both append independent uniform colors.
    survival=F(1)
    hit=F(0)
    for _ in range(n):
        hit += survival*t
        survival *= 1-t
    assert hit==1-(1-t)**n
    assert hit <= n*t
    # Distinct rows are first jump time and all-zero word.
    d=[-hit]+[t*(1-t)**j for j in range(n)]
    mult=copies**n
    assert sum(abs(x/mult)*mult for x in d)==2*hit
    assert max(abs(x/mult) for x in d)==hit/mult


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    count=0
    for h in (1,3,5,7):
        for n in (h-1,h,h+1,2*h,3*h):
            for t in (F(1,6*h*h),F(1,2**128)):
                check(h,t,n)
                count+=1
    print("occupancy and noise comparisons",count)
    for n in (1,7,37):
        for t in (F(1,3),F(1,2**200)):
            for c in (1,17,2**80):
                split(n,t,c)
    print("nonstationary splits",18)
