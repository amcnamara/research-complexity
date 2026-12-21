"""Exact sparse physical cuts of a reduced clock and fragile projector tests."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
import numpy as np


def cut_rank(entries, remaining):
    rows = defaultdict(dict)
    mask = (1 << remaining)-1
    for i,j,c in entries:
        left = (i >> remaining, j >> remaining)
        right = (i & mask, j & mask)
        assert right not in rows[left]
        rows[left][right] = c
    # Sparse echelon with integral rows. Clearing each pivot never
    # discards a row unless it is rationally dependent.
    basis = {}
    seen = set()
    for row in rows.values():
        key = tuple(sorted(row.items()))
        if key in seen:
            continue
        seen.add(key)
        while row:
            j = min(row)
            if j not in basis:
                basis[j] = row
                break
            y = basis[j]
            xj, yj = row[j], y[j]
            row = {k:v for k in row.keys()|y.keys()
                   if (v := yj*row.get(k,0)-xj*y.get(k,0))}
    return len(basis)


def clock():
    # Two-bit scratch registers, one-bit data, one selector,
    # Alice and Bob contiguous. Both nontrivial shifts and phase controls.
    L = 4
    D = 1 << 11
    total = 2*L+11
    scale = 8*L
    entries = []
    def pos(a,t):
        return 1 << (11 + (L-1-t if a==0 else L+t))
    def connect(i,j,w):
        entries.extend(((i,j,w),(j,i,w)))
    def gate(x,a,t):
        if t == 2:
            return x, 1-2*((x>>10)&(x>>5)&x&1)
        i = 8-2*a
        j = i-5
        for bit in (i,j):
            if ((x>>bit)^(x>>(bit+1)))&1:
                x ^= 3<<bit
        return x, 1-2*((x>>i)&(x>>j)&1)
    for x in range(D):
        connect(pos(0,0)+x, pos(1,0)+x, -scale)
        for a in (0,1):
            for t in range(L-1):
                z, sign = gate(x,a,t)
                connect(pos(a,t)+z,pos(a,t+1)+x,-scale*sign)
                u = pos(a,t)+x
                entries.append((u,u,2*scale))
            u = pos(a,L-1)+x
            entries.append((u,u,12*L-1))
            entries.append((u,u^(1<<10),(2*a-1)*(4*L+1)))
    trace = sum(c for i,j,c in entries if i==j)
    assert F(trace,scale*D) == 4*L-1-F(1,4*L)
    ranks = [cut_rank(entries, total-k) for k in range(1,total)]
    assert max(ranks) <= 256
    return ranks


def clipped_phase():
    rng = np.random.default_rng(9945)
    count = 0
    for H, rank, b in product((8,16,32), (1, 3), (1, 2)):
        sign = np.array([[(-1)**((i&j).bit_count()) for j in range(H)]
                         for i in range(H)])
        for skew in (1, 3, H):
            def local(k):
                z = rng.normal(size=(k*H,rank))+1j*rng.normal(size=(k*H,rank))
                z[:k,:] *= skew
                return z
            a, c = local(2), local(3)
            a[:,0] *= 1e-8
            raw = (a@c.T).reshape(H,2,H,3)
            raw /= np.linalg.norm(raw)
            p = (abs(raw)**2).sum((1,2,3))
            q = (abs(raw)**2).sum((0,1,3))
            excess = np.maximum(p-1/H,0).sum()+np.maximum(q-1/H,0).sum()
            x = raw*np.minimum(1,1/np.sqrt(H*p))[:,None,None,None]
            x *= np.minimum(1,1/np.sqrt(H*q))[None,None,:,None]
            assert np.linalg.norm(raw-x)**2 <= excess+1e-12
            # Project onto the worst b-dimensional singular support.
            def worst(z):
                t = (z*sign[:,None,:,None]).reshape(2*H,3*H)
                return np.linalg.norm(np.linalg.svd(t, compute_uv=False)[:b])
            assert worst(x) <= min(1, b**.5*rank*H**(-.25))+1e-12
            assert worst(raw) <= worst(x)+excess**.5+1e-12
            count += 1
    return count


if __name__ == "__main__":
    print("exact sparse cut ranks", clock())
    print("worst local projections", clipped_phase())
