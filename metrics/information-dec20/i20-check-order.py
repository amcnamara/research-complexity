"""Independent table and strip checks. NumPy only for floating-point tests."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import exp

import numpy as np


def parity(x):
    return x.bit_count() % 2


def four():
    # Low bit is the shared toggle. Upper two bits are unrestricted.
    E = [x for x in range(16) if not parity(x)]
    lifts = [(0,)*4] + [tuple(1+2*(a >> j & 1)+4*(b >> j & 1)
                              for j in range(4)) for a, b in product(E, repeat=2)]
    assert sum(s.count(1) % 2 for s in lifts) == 24
    tables = 0
    for first, second in product(lifts, repeat=2):
        # Arbitrary base bits only permute cells of each table.
        for k in range(1, 4):
            for cols in combinations(first+second, k):
                flip = sum((x == 1) << j for j,x in enumerate(cols))
                before = Counter(sum(parity(r & x) << j
                                     for j,x in enumerate(cols)) for r in range(8))
                assert before == Counter({x ^ flip:n for x,n in before.items()})
                tables += 1

    # Full all-hit probability for one reserved face. Conditional on
    # success of the toggle, rows consist of four complementary pairs.
    for subset in range(256):
        B = {x for j,x in enumerate(E) if subset >> j & 1}
        hits = sum(all(x ^ u ^ v ^ w in B for u,v,w in
                       product([0,15], [0,a], [0,b]))
                   for x,a,b in product(E,repeat=3))
        mu = F(len(B), 8)
        cond = F(hits, 512)
        pair = F(sum(x ^ 15 in B for x in B), 8)
        assert cond >= pair**4
        assert (mu+cond)/2 >= ((mu+pair)/2)**4 >= mu**8
        if len(B) == 1:
            assert cond == 0
    print("exact lower marginal tables", tables, "all 256 events",
          "reserved parity switch", F(24, 128))


def obstruction():
    # Independent directions with all prefixes frozen outside
    # successful blocks, here literally coexisting as columns.
    for d in (5, 6, 7):
        final = [1 << i for i in range(d-1)] + [2**(d-1)-1]
        levels = [[x % 2**k for x in final] for k in range(d)]
        cols = sorted(set(sum(levels, [])))
        idx = {x:j for j,x in enumerate(cols)}
        # Every preserved short table forces every valid output sign
        # assignment to obey all the following dependencies.
        deps = {sum(1 << idx[x] for x in xs)
                for k in range(1,5) for xs in combinations(cols,k)
                if sum(1 for y in range(d)
                       if sum((x >> y) & 1 for x in xs) % 2) == 0}
        allowed = [a for a in range(2**len(cols))
                   if not any(parity(a & m) for m in deps)]
        assert len(allowed) == 2**(d-1)
        assert all(sum(a >> idx[x] & 1 for x in final) % 2 == 0
                   for a in allowed)
        print("prefix saturation", d, len(cols), "columns",
              len(allowed), "possible rows, no parity change")


def strips():
    rng = np.random.default_rng(20261220)
    probes = 0
    for d in range(2, 7):
        N = 2**d
        atoms = np.array(list(product(range(4), *([range(2)]*(d-1)))))
        k = len(atoms)
        p = np.zeros((2,k))
        weights, contrasts = [], []
        for i in range(2):
            raw = rng.integers(1, 25, size=k).astype(float)
            raw[atoms[:,0] == 3] = 0
            if i:
                raw[0] = 1e-11
            p[i] = raw/raw.sum()
            # Faces share the entire slice at first coordinate one.
            for lo in [0,1]:
                sel = np.isin(atoms[:,0], [lo,lo+1])
                sign = (-1.)**((atoms[sel].sum(axis=1)-lo) % 2)
                weights.append(p[i,sel].min()/(2*N))
                contrasts.append(abs(sign @ np.log(p[i,sel])))
        weights, contrasts = np.array(weights), np.array(contrasts)
        score = weights @ (1-1/np.cosh(contrasts/2))/2
        P = np.outer(*p).ravel()
        positive = P > 0
        # Dense factors, each missing one color across BOTH blocks.
        logq = np.zeros((k,k))
        for j in range(d):
            _, index = np.unique(np.delete(atoms,j,axis=1),axis=0,return_inverse=True)
            shape = (index.max()+1,)*2
            logq += rng.normal(size=shape)[np.ix_(index,index)]
        for smoothing in (1.,1e-9,0.):
            q = np.exp(logq)
            q[atoms[:,0]==0] *= smoothing
            q = q.ravel()/q.sum()
            assert np.sqrt(P*q).sum() <= exp(-score)+1e-13
            if not smoothing:
                section = np.repeat(atoms[:,0] == 0, k)
                assert q[section].sum() == 0 < P[section].sum()
                continue
            L = np.log(q[positive]/P[positive])
            for t in [-5.,-0.01,0.,0.007,0.31,2.,2*np.pi/max(contrasts)]:
                for x in [0.,.13,.5,.89,1.]:
                    z = x+1j*t
                    A = (P[positive]*np.exp(z*L)).sum()
                    H = weights @ (1-z-np.sinh((1-z)*contrasts)/np.sinh(contrasts))
                    assert abs(A)*exp(H.real) <= 1+1e-12
                    if x == 0:
                        assert abs(H.real-weights @ (1-np.cos(t*contrasts))) < 1e-14
                    if x == .5 and t == 0.:
                        assert abs(H.real-score) < 1e-14
                    probes += 1
    print("complex probes", probes, "plus 5 null sections")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    four()
    obstruction()
    strips()
