"""Exact Walsh-frame mask tests and multiscale cut controls."""
from fractions import Fraction as F
from itertools import product


def walsh_frame(n):
    k = n.bit_length()-1
    assert n==2**k and not k%2
    head=2**(k//2-1)
    # The first head columns have total energy one half. The remaining
    # columns have common singular value squared 1/(2(n-head)).
    raw=[[sum((-1)**(((i&a).bit_count()+(j&a).bit_count()+a%3)%2)
              for a in range(head,n))
          for j in range(n)] for i in range(n)]
    energy=[[F(x*x,2*n*n*(n-head)) for x in row] for row in raw]
    assert all(sum(row)==F(1,2*n) for row in energy)
    assert all(sum(col)==F(1,2*n) for col in zip(*energy))
    variance=sum(x*x for row in energy for x in row)/4
    assert variance<=F(1,16*n)
    if n==4:
        # Biased mask selection can favor crossing the copied test.
        fair=tilted=second=F(0)
        for a in product((-1,1),repeat=2*n):
            score=F(0)+sum(energy[i][j] for i in range(n) for j in range(n)
                      if a[i]!=a[n+j])
            fair+=score/2**(2*n)
            second+=score**2/2**(2*n)
            tilted+=score*(1-a[0]*a[n])/2**(2*n)
        assert fair==F(1,4) and second-fair**2==variance
        assert tilted-fair==energy[0][0]/2


def ladder(k):
    # n=k*4^(4k), shells with energy 1/(2k) each and scaled squared
    # singular value just above a preselected dyadic cutoff.
    n=k*4**(4*k)
    shells=[(n//(4*k*4**j),2*4**j) for j in range(k,2*k)]
    used=sum(x for x,y in shells)
    shells.append((n-used,F(n,2*(n-used))))
    assert sum(x*y for x,y in shells)==n
    charges=[F(4**j*sum(x for x,y in shells if y>4**j),n)
             for j in range(k,2*k)]
    assert min(charges)<=F(1,2*k)
    assert sum(charges)<=F(4,3)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for n in (4,16,64):
        walsh_frame(n)
    for j in range(1,33):
        ladder(j)
    print("three delocalized Walsh pairs, 256 masks, 32 multiscale ladders")
