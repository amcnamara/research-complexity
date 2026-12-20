"""Paired split witness, signed adaptive comparison and large-log scales."""
from fractions import Fraction as F
from math import comb, log
from itertools import product


def kernel(j, k):
    # Uniform-angle mean of F_k(2 theta) cos(j theta).
    return F(max(2*k-abs(j), 0), 2*k) if j % 2 == 0 else F(0)


def gap(j, k):
    return kernel(j+4*k, k)+kernel(j-4*k, k)


def moment(j,k):
    return sum(comb(j,l)*gap(j-2*l,k) for l in range(j+1))/2**j


def spectral():
    n = 0
    for k in range(2,51):
        assert kernel(0,k) == 1 and gap(0,k) == 0
        for j in range(k+1):
            assert moment(j,k) == 0
            n += 1
        d = sum(F(4,j*(j*j-1))*gap(j,k) for j in range(2,6*k+2,2))
        assert d >= F(2,125*k*k)
    return n


def compare(t, b, alpha, path):
    # Paired law, spare mass, and history-dependent output probabilities.
    p = [b*(1+t),b*(1-t),1-2*b]
    assert min(p)>=0 and sum(p)==1
    direct = derived = F(1)
    state = 1
    for reply in path:
        kernel = [F(1,2)+alpha*((state*i+2*state+i)%5-2)/12 for i in range(3)]
        if reply == 0:
            kernel = [1-q for q in kernel]
        base = sum(x*y for x,y in zip([b,b,1-2*b],kernel))
        slope = b*(kernel[0]-kernel[1])
        direct *= sum(x*y for x,y in zip(p,kernel))
        kappa = 2*b*alpha
        mixed = F(0)
        for s in (-1,1):
            obs = base+s*slope/kappa
            assert 0 <= obs <= 1
            mixed += (1+s*kappa*t)*obs/2
        derived *= mixed
        state = 2*state+reply
    assert direct == derived


def replay():
    count = 0
    for t,b,alpha in product((F(-1),F(-1,3),F(0),F(2,5),F(1)),
                             (F(1,2), F(1,10**40)), (F(1,5), F(99,100))):
        for path in product((0,1),repeat=6):
            compare(t,b,alpha,path)
            count += 1
    return count


def allocation():
    count = 0
    for size in (1000, 10**6, 10**12):
        h = log(size)
        for logN in (2*h+log(h), size, size**3):
            logR = log(1000)+log(h)/2-logN/2
            assert logR <= 0 and 2-logR <= logN
            if logN >= size:
                # Divide both risk expressions by sigma^2 before evaluating.
                U2 = size**2 / h**3
                ratio = (U2+size*(1+logN-h)**2)/(U2+logN**2)
                assert size/2 < ratio < 2*size
            count += 1
    return count


print("moment equalities", spectral(), "signed histories", replay(), "log controls", allocation())
