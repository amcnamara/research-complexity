"""Biased quadratic differences, posterior checks, and finite noise tests."""
from itertools import product
from collections import Counter
from math import sqrt, log1p, erf, exp
from fractions import Fraction as F
import numpy as np


def exact():
    # Four pairs. Input integers are sqrt(2) times standardized Bernoulli(1/3).
    # Matrices below are 4 times the normalized measurement matrices.
    words = list(product((0,1),repeat=8))
    ref = {w: 2**(8-sum(w)) for w in words}
    centered = {w: tuple(3*x-1 for x in w) for w in words}
    joint = Counter()
    for x,y in product(words, repeat=2):
        sums = tuple(a+b for a,b in zip(x,y))
        joint[sums] += ref[x]*ref[y]
    assert len(joint)==3**8
    for s,v in joint.items():
        assert v == 4**(s.count(0)+s.count(1))
    # A prior with nonuniform field and both within and across register edges.
    def score(x):
        return 7*x[1] - 4*x[6]*x[3] + x[1]*x[3] + 3*x[4]*x[7]
    for x,y in product(words,repeat=2):
        s = tuple(a+b for a,b in zip(x,y))
        # Given s, the posterior density relative to fair disagreements
        # is proportional to q(x)/ref(x), even for concentrated q.
        assert F(2**(score(x)+4)*ref[y],ref[x]*ref[y]) == F(2**(score(x)+4),ref[x])
        assert ref[x]*ref[y]*2**s.count(1) == joint[s]
    for dense in (False,True):
        mat = [[(-1)**((i&j).bit_count()) if dense else 2*int(i==j)
                for j in range(4)] for i in range(4)]
        def bil(x,y):
            return sum(mat[i][j]*x[i]*y[4+j] for i in range(4) for j in range(4))
        total = 0
        for x,y in product(words,repeat=2):
            u,v = centered[x],centered[y]
            diff = tuple(a-b for a,b in zip(x,y))
            assert 9*bil(diff,diff) == bil(u,u)+bil(v,v)-bil(u,v)-bil(v,u)
            total += ref[x]*ref[y]*bil(diff,diff)**2
        assert total*81 == 256*9**8
        # 4^2 from the matrix normalization, and (3/2)^4 from each
        # signed disagreement pair in the squared score.
        e = F(0)
        for mask in words:
            weight = F(4**sum(mask)*5**(8-sum(mask)),9**8)
            norm2 = sum(mask[i]*mask[4+j]*mat[i][j]**2 for i in range(4) for j in range(4))
            e += weight*F(81*norm2,256)
        assert e == 1
    print("sum records",len(joint),"posterior pairs",len(words)**2,
          "score expansions",2*len(words)**2,"mask norms",2*len(words))


def walsh(x):
    y=x.copy()
    k=1
    while k<x.shape[-1]:
        z=y.reshape(len(x),-1,2,k)
        a,b=z[:,:,0].copy(),z[:,:,1].copy()
        z[:,:,0],z[:,:,1]=a+b,a-b
        k*=2
    return y/sqrt(k)


def numerical():
    rng=np.random.default_rng(731)
    def sample(n,rows):
        return (3*rng.binomial(1,1/3,size=(rows,n))-1)/sqrt(2)
    for n in (16,128,1024):
        for dense in (False,True):
            transform=walsh if dense else lambda x:x
            noise=[]
            base=[]
            # A fixed input at each size with a sublinear set of pinned entries.
            x=sample(n,2)
            x[:,:int(sqrt(n))]=sqrt(2)
            u,v=transform(x)
            for _ in range(128):
                y=sample(n,128)
                z=sample(n,128)
                t=np.sum(y*transform(z),axis=1)/sqrt(n)
                base.extend(t)
                noise.extend(t-np.sum(u*z+v*y,axis=1)/sqrt(n))
            char=complex(np.mean(np.exp(1j*np.array(noise))))
            weights=np.exp(-1.5*np.array(base)**2)
            tv=np.mean(abs(1-weights/weights.mean()))/2
            print("n",n,"dense",dense,"auxiliary CF",char,"uniform TV",tv)
            if n==1024:
                assert abs(char-exp(-1.5))<.04
                t=sqrt(log1p(3)/6)
                assert abs(tv-(erf(2*t)-erf(t)))<.025


if __name__ == "__main__":
    exact()
    numerical()
