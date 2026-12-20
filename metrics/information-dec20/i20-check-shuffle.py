"""Independent compressed two-layer shuffle and copy-law checks.
All matrix and probability checks use integers or fractions.
"""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter

import numpy as np


def signs(n):
    return np.array([(-1)**i.bit_count() for i in range(n)],dtype=np.int64)


def sparse():
    theta = {i:(-1)**i.bit_count()*(i.bit_count()-1) for i in range(16)}
    S = [i for i in theta if theta[i]]
    assert len(S) == 12 and sum(theta.values()) == 0
    for j in range(4):
        for value in range(2):
            assert sum((i >> j & 1) == value for i in S) < 8
    plus = [i for i in S for _ in range(theta[i])]
    minus = [i for i in S for _ in range(-theta[i])]
    assert len(plus) == len(minus) == 9
    for k in (1,2):
        for coords in combinations(range(4),k):
            def table(words):
                return Counter(tuple(i >> j & 1 for j in coords) for i in words)
            assert table(plus) == table(minus)
    return np.array(plus+[0]*7),np.array(minus+[0]*7)


def slots():
    # A permutation with one fixed point and a single nonzero orbit.
    # Its powers preserve xor. The tests below establish all needed
    # index incidences directly, independently of this description.
    cycle = (1,2,4,8,3,6,12,11,5,10,7,14,15,13,9)
    perm = np.zeros(16,dtype=np.int64)
    perm[list(cycle)] = list(cycle[1:]+cycle[:1])
    assert all(perm[x ^ y] == perm[x] ^ perm[y] for x in range(16) for y in range(16))
    schedule = []
    base = np.arange(16)
    even = signs(32) > 0
    for _ in range(15):
        for a,b in product(range(16),repeat=2):
            idx = np.empty(32,dtype=np.int64)
            idx[even] = base ^ a
            idx[~even] = base ^ b
            schedule.append(idx)
        base = perm[base]
    schedule = np.array(schedule)
    assert schedule.shape == (3840,32)
    for j in range(32):
        assert np.all(np.bincount(schedule[:,j]) == 240)
        for k in range(j):
            counts = np.bincount(16*schedule[:,j]+schedule[:,k],minlength=256)
            expected = 16*(1-np.eye(16,dtype=int)) if even[j] == even[k] else np.full((16,16),15)
            assert np.array_equal(expected,counts.reshape(16,16))
    return schedule


def columns(words):
    return np.stack([np.ones_like(words)] + [(words >> j) & 1 for j in range(4)],axis=-1)


def shuffle():
    a,b = sparse()
    idx = slots()
    even = signs(32) > 0
    X = np.where(even,a[idx],b[idx])
    Y = np.where(even,b[idx],a[idx])
    assert np.all((X == 15) @ signs(32) == 3)
    assert np.all((Y == 15) @ signs(32) == -3)
    # Constant plus the four letter-1 columns also generate letter-0.
    x = columns(X).reshape(len(X),-1)
    y = columns(Y).reshape(len(Y),-1)
    assert np.array_equal(x.T @ x,y.T @ y)  # includes repeated leaves
    assert np.all((x-y).sum(axis=0) == 0)

    pad = np.zeros((256,32),dtype=np.int64)
    W = np.zeros((8192,32),dtype=np.int64)
    outer = signs(len(W)) > 0
    W[outer] = np.vstack([X,pad])
    W[~outer] = np.vstack([Y,pad])
    return W.ravel()


def prefixes(W):
    m = len(W).bit_length()-1
    assert 2**m == len(W) and m == 18
    assert np.dot(signs(len(W)),W == 15) == 23040
    C = columns(W)
    signed = C * signs(len(W))[:,None]
    count = 0
    # Any two shorter folds omit the last bit. Pair the full columns
    # with every fixed suffix and prefix length, including full length.
    for j in range(m+1):
        short = C.reshape(2**j,-1,5)
        unit = signed.reshape(2**j,-1,5).sum(axis=1)
        checks = unit.T @ short.reshape(2**j,-1)
        assert not checks.any()
        count += checks.size
    # Positive control: the degree-three term on the first three sites
    # does survive. The array cannot certify cancellation at order three.
    assert np.dot(signs(len(W)),(W & 7) == 7) == 7680
    print("depth",m,"rows",len(W),"fold checks",count,"signed log_2 ratio",23040)


def copies(W):
    # At the last split, allowed differences are exactly the span
    # of the four bit-column differences of the constructed two halves.
    # Repeated comparison rows need be considered only once for rank.
    rows = np.unique(columns(W).reshape(-1,2,5)[:,:,1:],axis=0)
    zero = np.zeros(4,dtype=np.int64)
    assert any(np.array_equal(a,zero) and np.array_equal(b,zero) for a,b in rows)
    # Padding separates different constants, and constants other than
    # zero from the witness halves. Separate the all-zero constant too.
    M = np.column_stack((rows[:,1]-rows[:,0],rows[:,0,0]))
    basis = {}
    for row in M.tolist():
        v = list(map(F,row))
        for j in range(len(v)):
            if v[j] == 0:
                continue
            if j not in basis:
                basis[j] = [x/v[j] for x in v]
                break
            v = [x-v[j]*y for x,y in zip(v,basis[j])]
    assert len(basis) == 5
    # Probe the actual class relation on [constant 3, first half,
    # constant 15, second half, constant 0] under synthetic masses.
    p = {0:F(0),1:F(2,9),2:F(4,9),3:F(1,3),4:F(0)}
    cell = (2,1,0,1,3)
    h = {i:sum(p[j] for j in p if cell[j] == cell[i]) for i in p}
    joint = {(i,j): (p[i]*p[j]/h[i] if cell[j]==cell[i] and h[i] else F(0))
             for i,j in product(p,repeat=2)}
    for i in p:
        assert sum(joint[i,j] for j in p) == sum(joint[j,i] for j in p) == p[i]
        for j in p:
            if cell[i] == cell[j]:
                assert joint[i,j] >= p[i]*p[j]
    # An exact joint phase that couples two independently copied blocks.
    phase = {(i,j): (1j)**((i*j+i+2*j)%4) for i,j in product(p,repeat=2)}
    val = [(F(int(v.real)),F(int(v.imag))) for v in phase.values()]
    z = dict(zip(phase,val))
    avg = [sum(p[i]*p[j]*z[i,j][k] for i,j in phase) for k in range(2)]
    two,imag = F(0),F(0)
    for (i,u),(j,v) in product(joint,repeat=2):
        a,b = z[i,j]
        c,d = z[u,v]
        two += joint[i,u]*joint[j,v]*(a*c+b*d)
        imag += joint[i,u]*joint[j,v]*(b*c-a*d)
    assert imag == 0 and 1 > two > sum(x*x for x in avg)
    print("conditional copy",two,"versus",sum(x*x for x in avg))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    W = shuffle()
    prefixes(W)
    copies(W)
