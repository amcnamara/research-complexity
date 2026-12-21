"""Exact small word calculations in rational coordinates. Python 3.13."""
from fractions import Fraction as F
from itertools import product
from math import comb,prod

lam = F(99,100)


def table(r,n,b):
    k = 2*r-3
    a = 1-F(1,n)
    c = {j:F(comb(k,j),2**(k-1)) for j in range(b,k+1,2)}
    assert sum(c.values()) == 1
    assert (1-F(1,n))**2 * n > 4*(k+1)**2  # cone slack
    assert n >= lam*200**2
    w = [a**(j+1) for j in c]
    def g(t):
        return sum(q*x**t for x,q in zip(w,c.values()))
    # D after dividing the jth lower coordinate by beta v_j.
    def signed(col):
        _,*z = col
        return (sum(q*t for q,t in zip(c.values(),z))/n,
                *(q*t for q,t in zip(w,z)))
    pi = (F(1),)*r
    def advance(state,y):
        return tuple((state[0]*p+y*d)/2 for p,d in zip(pi,signed(state)))
    def mass(word,noise):
        col = pi
        for sign in word:
            old = col[0]
            col = advance(col,sign*noise)
            assert col[0] > 0
            # Cone check, in the rescaled coordinates.
            assert sum(q*t*t for q,t in zip(c.values(),col[1:])) <= n*col[0]**2
            if noise == lam:
                assert abs(2*col[0]/old-1) <= lam*200/n
        return col[0]
    return g,mass


def runs(bits):
    run = 0
    for bit in bits+(0,):
        if bit:
            run += 1
        elif run:
            yield run
            run = 0


def masks(probs):
    # Walsh transform with +1 indexed before -1.
    arr = list(probs)
    d = 1
    while d<len(arr):
        for j in range(0,len(arr),2*d):
            for i in range(j,j+d):
                x,y = arr[i],arr[i+d]
                arr[i],arr[i+d] = x+y,x-y
        d *= 2
    return arr


def nonsingular(mat):
    for j in range(len(mat)):
        pivot = next(k for k in range(j,len(mat)) if mat[k][j])
        mat[j],mat[pivot] = mat[pivot],mat[j]
        for k in range(j+1,len(mat)):
            f = mat[k][j]/mat[j][j]
            mat[k] = [x-f*y for x,y in zip(mat[k],mat[j])]


def check(r,n,h):
    k = 2*r-3
    a = 1-F(1,n)
    words = list(product((1,-1),repeat=h))
    subsets = list(product((0,1),repeat=h))
    scores = [F(sum(prod(w[:j]) for j in range(h))**2,h) for w in words]
    samples,coeffs = [],[]
    for b in range(2):
        g,mass = table(r,n,b)
        def moment(t):
            return g(t-1)/n if t else F(1)
        nonsingular([[moment(i+j) for j in range(r)] for i in range(r)])
        # Two adjacent blocks are dependent but a single omission separates.
        assert moment(2) != moment(1)**2
        for s,t in product(words[:5], words[-5:]):
            x,y = s[:3],t[-2:]
            assert sum(mass(x+(sign,)+y,1) for sign in (1,-1)) == mass(x,1)*mass(y,1)
        for decay in (1,lam):
            law = [mass(w,decay) for w in words]
            assert sum(law)==1
            coeff = masks(law)
            for mask,v in zip(subsets,coeff):
                assert v == prod(moment(j)*decay**j for j in runs(mask))
            if decay == 1:
                mean = sum(t*p for t,p in zip(scores,law))
                assert mean == 1+F(2,h)*sum((h-j)*moment(j) for j in range(1,h))
                assert sum(t*t*p for t,p in zip(scores,law)) <= 10
            else:
                samples.append(law)
                coeffs.append(coeff)
    for mask,x,y in zip(subsets,*coeffs):
        lengths = list(runs(mask))
        assert 0 <= x-y <= lam**sum(lengths)*sum(t**k for t in lengths)/n**(k+len(lengths))
        if len(lengths)==1:
            t = lengths[0]-1
            assert x-y == lam**(t+1)*a**t*(1-a**t)**k/(n*2**(k-1))
    l2 = sum((x-y)**2 for x,y in zip(*coeffs))
    assert l2 == 2**h*sum((x-y)**2 for x,y in zip(*samples))
    chi = sum((x-y)**2/y for x,y in zip(*samples))
    assert chi*(1-lam*200/n)**h <= l2
    return len(words)


if __name__ == "__main__":
    sizes = [check(r,2**16,7) for r in (3,4,5)]
    print("word and mask counts per pair",sizes)
    print("word laws and coefficients each",4*sum(sizes))
    print("gap identities",2*25*len(sizes),"full minors",2*len(sizes))
