"""Exact controls. Arrays are stored by multiplicity, never expanded."""
from fractions import Fraction as F
from math import prod


def adjusted(d, L):
    # n=2^L. Scaled nodes in (0,1) are certified by sign isolation.
    assert L%2 == 0
    t = 1 << (L//2)
    n, m = t*t, t//L
    a = [F(i,d+1) for i in range(1,d+1)]
    w = F(m,t)
    beta = 1-w*sum(a)
    n1,n2 = n-d*m,t*L**2
    x,y = t*beta/n1,t*beta/n2
    assert 0 < x < y < 1 and 0 < n2 < n1
    assert (n1*x+m*sum(a))/t == 1
    f = [None] + [sum(v**k for v in a) for k in range(1,d+1)]
    target = [None] + [f[k]+beta/w*(x**(k-1)-y**(k-1)) for k in range(1,d+1)]
    # Newton identities, polynomial stored in descending degree.
    poly = [F(1)]
    for k in range(1,d+1):
        poly.append(-sum(poly[k-j]*target[j] for j in range(1,k+1))/k)
    for j in range(d+1):
        z = F(2*j+1,2*(d+1))
        assert sum(c*z**(d-i) for i,c in enumerate(poly))*(-1)**(d-j) > 0
    # The d changes of sign certify d distinct real roots, one per interval.
    powers = [None]
    for k in range(1,d+1):
        powers.append(-k*poly[k]-sum(poly[i]*powers[k-i] for i in range(1,k)))
        assert powers[k] == target[k]
        assert m*f[k]+n1*x**k == m*powers[k]+n2*y**k
    assert (n2*y + m*powers[1])/t == 1


def integer(d,r):
    coeff = [1]
    for j in range(1,d+1):
        coeff = [x-r**j*y for x,y in zip([0]+coeff,coeff+[0])]
    n = 2**d*r**(d*(d+1)//2)
    assert sum(map(abs,coeff)) <= n
    z = sum(max(0,c)*r**k for k,c in enumerate(coeff))
    assert 2*z == prod(r+r**j for j in range(1,d+1))
    assert n*r**(2*d) <= z*z
    for j in range(1,d+1):
        assert sum(c*r**(k*j) for k,c in enumerate(coeff)) == 0
    signed = sum(k*c*r**k for k,c in enumerate(coeff))
    assert signed == r*prod(r-r**j for j in range(2,d+1))
    assert abs(signed)*2 >= z
    return d


if __name__ == "__main__":
    cases = [(4,512), (4,1024), (5,1024), (5,2048), (6,4096)]
    for d,L in cases:
        adjusted(d,L)
    print("exact root-isolation lists (d, log2 n)", cases)
    print("matched integer powers",sum(integer(d,r) for r in (16,32,64) for d in range(4,13)))
