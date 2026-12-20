"""Independent finite channel matrices for the 13-letter walk.
Floating diagnostics only. The exact off-span calculation is in Lean.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod, sqrt
import numpy as np


def modulus(m,p):
    n = p
    while n*n <= 2*m:
        n *= p
    return n


def index(k, sizes):
    return np.concatenate([np.eye(a)[k % a] for a in sizes])/sqrt(2)


def shift(j, sizes):
    n = sum(sizes)
    M = np.zeros((n,n))
    k = 0
    for size in sizes:
        M[k:k+size,k:k+size] = np.roll(np.eye(size), j, axis=0)
        k += size
    return M


def diag(*blocks):
    n = sum(len(a) for a in blocks)
    M = np.zeros((n,n))
    i = 0
    for a in blocks:
        M[i:i+len(a),i:i+len(a)] = a
        i += len(a)
    return M


def cross(m, ps, qs, base, b):
    # Allocate entries by recording all desired cyclic correlations for a pair.
    pairs = [np.zeros((p,q)) for p,q in zip(ps,qs)]
    for k in range(-m,m+1):
        t = base*8.**k
        corr = b/(sqrt(t)/2-1/sqrt(t))
        choices = [(j,k%p,k%q) for j,(p,q) in enumerate(zip(ps,qs))
                   if k == 0 or (k%p != 0 and k%q != 0)]
        assert choices
        for j,v,w in choices:
            assert pairs[j][v,w] == 0
            pairs[j][v,w] = 2*corr/len(choices)
    C = np.zeros((sum(ps),sum(qs)))
    C[:ps[0],:qs[0]], C[ps[0]:,qs[0]:] = pairs
    for M in pairs:
        assert M[0,0] == 1 and (M[1:,0] == 0).all() and (M[0,1:] == 0).all()
        assert np.sum(M[1:,1:]**2) < 1
    # Off-range collision: all four coordinates wrap, although g has changed.
    whole = prod(ps+qs)
    for k in [-whole, whole]:
        assert abs(index(k,ps) @ C @ index(k,qs)-1) < 1e-12
    return C


def controls(m,base):
    ps = [modulus(m,p) for p in [2,5]]
    qs = [modulus(m,p) for p in [3,7]]
    b = -.5 if base == 1 else .5
    C = cross(m,ps,qs,base,b)
    a, h = C.shape
    n = 2*a+h
    I = np.eye(n)
    X, Z, U = I[:a], I[a:2*a], I[2*a:]
    x, z, u = X.T @ X, Z.T @ Z, U.T @ U
    c = (X.T @ Z + Z.T @ X)/2
    G = x+z+(17/116)*(u-c)
    eig, Q = np.linalg.eigh(G)
    assert eig.min() > .14
    root = (Q*np.sqrt(eig)) @ Q.T
    inv = (Q/np.sqrt(eig)) @ Q.T
    # Terminal effects in the original basis. The sign just exchanges outputs.
    V = X/2-Z
    T = V.T @ V+b*b*u
    cross_term = b*(V.T @ C @ U+U.T @ C.T @ V)
    minus = 17/8*(T-cross_term)
    plus = 17/8*(T+cross_term+1.5*u)
    ends = [x+z]*2+[x+z-2*c,x+z+2*c]
    ends += [(156*x+352*z)/16,(478*x+180*z)/16] + 2*[minus,plus]
    assert min(np.linalg.eigvalsh(E).min() for E in ends) > -1e-10
    ends = [inv @ E @ inv /64 for E in ends]
    active = {}
    for j in [-1,0,1]:
        block = shift(j,ps)
        A = diag(8.**(j/2)*block,8.**(-j/2)*block,shift(j,qs))/8
        active[j] = root @ A @ inv
    # Each displacement occurs with both signs into permuted sectors.
    all_effects = sum(ends) + 2*sum(A.T @ A for A in active.values())
    err = np.linalg.norm(all_effects-I, ord=2)
    assert err < 1e-11

    def state(k):
        t = base*8.**k
        e = index(k,ps)
        return root @ np.concatenate((sqrt(t)*e,e/sqrt(t),index(k,qs)))

    for k in range(-m-2,m+3):
        t = base*8.**k
        y = state(k)
        trace = t+1/t
        assert abs(y@y/trace - 1) < 1e-12
        for j,A in active.items():
            assert np.linalg.norm(8*A@y-state(k+j)) < 1e-10*sqrt(trace)
        calc = np.array([y @ E @ y for E in ends])*64
        assert abs(calc.sum()/trace-183/4) < 1e-10
        if abs(k) <= m:
            expected = [trace,trace,trace-2,trace+2,
                        (156*t+352/t)/16, (478*t+180/t)/16]
            expected += 2*[17/8*(t/4+1/t+s*5/4) for s in [-1,1]]
            assert np.max(np.abs(calc-expected))/trace < 1e-10
    return err


# Exact hidden branch check. We carry coefficients on unnormalized rays.
# Each visible operation is multiplied by 64 and no hidden branch is observed.
def ray(label):
    if label == 0 or label == 1:
        return (F(1-label),F(0),F(label))
    t, sign = label
    return (t,F(sign),1/t)


@cache
def branches(label):
    x,y,z = ray(label)
    out = {"rest": {0:(156*x+352*z)/16,1:(478*x+180*z)/16}}
    for s, name in [(1,"+"),(-1,"-")]:
        out["R"+name] = {(F(1),s):(x+z)/2}
        out["P"+name] = dict.fromkeys((0,1),(x+z+2*s*y)/2)
        a = x/4+z
        if y:
            out["T"+name] = {(F(4),int(s*y*e)):(a+e*F(5,4))/2 for e in [1,-1]}
        else:
            out["T"+name] = {0:4*a,1:a/4}
        for j,letter in enumerate("BID",-1):
            if y:
                out[letter+name] = {(x*F(8)**j,int(s*y)):F(1)}
            else:
                out[letter+name] = {label:F(8)**(j*(1-2*label))}
    assert all(w >= 0 for split in out.values() for w in split.values())
    return out


def exact_words():
    # Compare the visible prefix obtained by summing all hidden histories against
    # the original scaled 3-coordinate transfer matrix in a separate calculation.
    mats = {"rest": ((156,0,352),(0,0,0),(478,0,180))}
    for s,z in [(1,"+"),(-1,"-")]:
        for name,t in zip("IBD",(16,2,128)):
            mats[name+z] = ((t,0,0),(0,16*s,0),(0,0,256//t))
        mats["R"+z] = ((8,0,8),(8*s,0,8*s),(8,0,8))
        mats["P"+z] = ((8,16*s,8),(0,0,0),(8,16*s,8))
        mats["T"+z] = ((16,0,64),(0,20*s,0),(1,0,4))
    nodes = [({0:F(1),1:F(1)},(1,0,1))]
    for _ in range(4):
        nxt = []
        for dist,v in nodes:
            for name,mat in mats.items():
                joint = Counter()
                for src,w in dist.items():
                    for dst,c in branches(src)[name].items():
                        if w*c:
                            joint[dst] += 16*c*w
                target = tuple(sum(a*b for a,b in zip(row,v)) for row in mat)
                decoded = tuple(sum(w*ray(dst)[i] for dst,w in joint.items()) for i in range(3))
                assert decoded == target
                nxt.append((joint,target))
        nodes = nxt
    print(len(nodes),"length-four words, exact hidden branch sums")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    exact_words()
    errors = [controls(m,base) for m,base in product((4,5,8,12,16), (1,4))]
    print("10 full-sector channel tests. Max spectral trace defect", max(errors))
