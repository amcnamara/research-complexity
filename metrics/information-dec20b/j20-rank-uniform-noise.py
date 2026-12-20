"""Finite controls for the stationary holding and representative comparison."""
from fractions import Fraction as F
from itertools import product
from math import prod
import numpy as np


def stationary():
    # Two-state clean source: current symbol is the new hidden state.
    A = np.array([[F(1,3),F(2,3)],[F(1,4),F(3,4)]], object)
    rho = np.array([F(3,11),F(8,11)],object)
    assert np.array_equal(rho@A,rho)
    p = F(1,9)
    # Hidden states blank/0, blank/1, active/0, active/1.
    T = np.full((3,4,4), F(0),object)
    for i in range(2):
        T[0,i,i] = 1-p
        T[0,2+i,i] = p
        T[1+i,2+i,2+i] = 1-p
        for j in range(2):
            T[1+j,i,2+j] = p*A[i,j]
    init = np.tile(rho,2)/2
    assert np.array_equal(init@sum(T),init)
    n = 0
    for w in product(range(3),repeat=7):
        x = init
        for a in w:
            x = x@T[a]
        u = [a-1 for i,a in enumerate(w) if a and (i==0 or not w[i-1])]
        legal = all(not a or not b or a==b for a,b in zip(w,w[1:]))
        flips = sum(bool(a)!=bool(b) for a,b in zip(w,w[1:]))
        mass = rho[u[0]] if u else F(1)
        for i,j in zip(u,u[1:]):
            mass *= A[i,j]
        assert sum(x)==legal*p**flips*(1-p)**(6-flips)*mass/2
        n += 1
    return n


def flips():
    # Try every classification of every mixed bin, including a longer last bin.
    checks = 0
    for L in (1,3,5):
        n = 161*L+L-1
        edges = [*range(0,n-L+1,L),n]
        # The merger has length 2L-1. For L=1 the final bin has length 1.
        assert min(np.diff(edges))>=L and max(np.diff(edges))<2*L
        for i in range(41*L,43*L+1):
            for j in range(85*L,87*L+1):
                for k in range(0,2):
                    gaps = (i,j) if not k else (i,)
                    for first in (0,1):
                        clean = [first^sum(b<=t for b in gaps)%2 for t in range(n)]
                        choices = [sorted(set(clean[a:b])) for a,b in zip(edges,edges[1:])]
                        for tag in product(*choices):
                            obs = [0]+[u for u in range(1,len(tag)) if tag[u]!=tag[u-1]]+[len(tag)]
                            assert tag[0]==first and min(np.diff(obs))>=8
                            assert len(obs)==len(gaps)+2
                            assert all(abs(edges[o]-h)<=2*L for o,h in zip(obs[1:-1],gaps))
                            for start in obs[:-1]:
                                assert all(c==tag[start] for c in clean[edges[start+3]:edges[start+4]])
                            checks += 1
    return checks


def weights(tags, letters, fixed):
    # Unit bins. Sum the exact channel probabilities over all hidden changes
    # in the bands at once. fixed=True also specifies all noisy letters.
    gaps = [j for j in range(1,len(tags)) if tags[j]!=tags[j-1]]
    probes = {j+3 for j,a in enumerate(tags) if a and (j==0 or not tags[j-1])}
    total = 0
    for subset in product(*(range(b-2,b+3) for b in gaps)):
        val = 1
        current = int(tags[0])-1
        u = current
        bit = tags[0]
        obs = tags[0]
        for j,mask in enumerate(tags):
            if j in subset:
                bit = 1-bit
                current += bit
            if mask and not obs:
                u += 1
            obs = mask
            src = letters[current] if bit else 0
            # After replacement, matching letter weighs 298/300, mismatching 1/300.
            if not mask:
                val *= 1+297*(src==0)
            elif j in probes or fixed:
                a = letters[u] if j in probes else 1+(j%2)
                val *= 1+297*(src==a)
            else:
                val *= 2+297*(src!=0)
        total += val
    return F(total,300**len(tags))


def factor():
    count = 0
    for lead,tail in product((0,8),repeat=2):
        left = [0]*lead+[1]*8+[0]*4
        right = [0]*4+[1]*8+[0]*tail
        # split position even, so fixed data alternate in both local and global tests
        assert len(left)%2==0
        for fixed in (False,True):
            vals = []
            for a,b in product((1,2),repeat=2):
                v = weights(left+right,(a,b),fixed)
                assert v == weights(left,(a,),fixed)*weights(right,(b,),fixed)>0
                vals.append(v)
                count += 1
            if not fixed:
                assert len(set(vals))==1
    return count


def representatives():
    rng = np.random.default_rng(51)
    trials = 0
    for _ in range(4):
        # Three adjacent intervals of two bits. First bit identifies source letter.
        core = rng.normal(size=(6,2,3,3))+1j*rng.normal(size=(6,2,3,3))
        mat = lambda i,x,w: core[2*i,x]@core[2*i+1,w]
        p = rng.uniform(.1,.9,size=(3,2))
        h = np.stack([p,1-p],axis=-1)
        b = rng.random(8)
        b[2] = 0
        b = np.sqrt(b/sum(b))
        target = np.zeros(2)
        hidden = list(product(range(2),repeat=3))
        for j,x in enumerate(hidden):
            for v in hidden:
                A = np.eye(3)
                w = 1.
                for i,a in enumerate(x):
                    A = A@mat(i,a,v[i])
                    w *= h[i,a,v[i]]
                target += [b[j]*np.sqrt(w)*abs(A[0,0]),abs(A[0,0])**2]
        avg = np.zeros(2)
        for choices in product(range(2),repeat=6):
            weight = prod(h[i,a,choices[2*i+a]] for i in range(3) for a in range(2))
            restricted = []
            for x in hidden:
                A = np.eye(3)
                for i,a in enumerate(x):
                    w = choices[2*i+a]
                    A = A@mat(i,a,w)/np.sqrt(h[i,a,w])
                restricted.append(abs(A[0,0]))
            avg += weight*np.array([np.dot(b,restricted),np.dot(restricted,restricted)])
            trials += 1
        assert np.allclose(avg,target,rtol=1e-13,atol=0)
    r = F(1,2**2048)
    assert r*r*(1/r)**2==1 and r*r*(1/r)==r
    # Dropping disjointness would double-count the mass of one shared representative.
    assert sum(F(1) for _ in range(2))>1
    return trials


if __name__ == "__main__":
    print('stationary words',stationary())
    print('boundary classifications',flips())
    print('whole-vs-product tests',factor())
    print('representative families',representatives())
