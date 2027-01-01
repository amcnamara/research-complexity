"""Exact root prescriptions, sparse graph overrides and fractional averages."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from trees import fork


def falling(n,r):
    return prod(range(n-r+1,n+1))


def root_side():
    counts = 0
    for n in range(8,305):
        D = 1 << (8*n-1).bit_length()
        K = 0
        while K*K <= n:
            for l in range(K+1):
                R = D//2 - (K-l)
                L = D//2 - l
                ways = falling(D//2,l)*falling(D//2,K-l)
                assert ways*4*2**K >= 3*falling(D,K)
                for a in range(5):
                    for b in range(5-a):
                        assert (falling(L,a)*falling(R,b)*8**(a+b)
                                >= 3**(a+b)*falling(D-K,a+b))
                        counts += 1
            K += 1
    return counts


def mixed():
    N, D = 24, 256
    # 0..3 one arbitrary root class, 4..9 and 10..13 two graph classes,
    # 14..19 ordinary paired bits, 20..21 an unpaired bit, 22..23 constants.
    P = [(14,15),(16,17),(18,19),(22,23)]
    root = [(0,1),(2,3)]
    groups = [((4,),(5,6,7,8,9)), ((10,11),(12,13))]
    G = {(i,j) for left,right in groups for i in left for j in right}
    # Extraneous, overlapping and ordinary edges of G, to check the override.
    G.update([(0,2),(1,5),(4,10),(14,15),(14,17),(16,22)])
    opposites = set(P) | {(i,j) for left,right in [root,*groups] for i in left for j in right}
    within = {e for sides in groups for side in sides for e in combinations(side,2)}
    edges = list(combinations(range(N),2))
    triples = [tuple(combinations(t,2)) for t in combinations(range(N),3)]
    count = tests = 0
    for mode in (0,1):
        # First required product is on 14,16 or on 14,20 and 14,21.
        # Choose distinct places with the required root sides. In
        # particular 14 is left and 16 and the unpaired copies right.
        out = []
        for seed in range(16):
            for flips in product((0,1),repeat=2+mode):
                right = {2,3,5,7,9,12,13,15,16,19,20,21,23}
                pos = {i:D+(D//2)*(i in right)+(37*i+13*seed)%(D//2) for i in range(N)}
                for (i,j),flip in zip(P[1:] if mode else P[2:],flips):
                    if flip:
                        pos[i],pos[j] = pos[j],pos[i]
                assert len(set(pos.values())) == N
                x = [0]*N
                for i in range(4):
                    x[i] = 1
                for i,j in P:
                    x[i] = x[j] = fork(pos[i],pos[j])
                if mode:
                    x[20] = x[21] = 1
                q = {}
                for i,j in edges:
                    w = fork(pos[i],pos[j])
                    q[i,j] = (1 if x[i] == w else -1) if x[i] and x[i] == x[j] else 0
                    assert q[i,j] <= min(int(x[i]==w),int(x[j]==w))
                    while w > 1:
                        w //= 2
                        assert q[i,j] <= 1-int(x[i]==w)-int(x[j]==w)
                out.append(q)
        # Unequal positive weights on placements, identical within each
        # swap orbit. Work in integers until after all triangle tests.
        wts = [1+i//(2**(2+mode)) for i in range(len(out))]
        den = sum(wts)
        Q = {e:sum(w*q[e] for w,q in zip(wts,out)) for e in edges}
        q = Q.copy()
        for e in opposites:
            q[e] = den
        for e in within:
            q[e] = -den
        assert all(q[e] <= Q[e] or e in G for e in edges)
        for tri in triples:
            s = sum(q[e] for e in tri)
            assert s <= den
            if opposites.intersection(tri):
                assert s == den
            count += 1
        assert sum(max(0,F(v,den)-F(1,256)) for v in q.values()) <= (4+2)*N+len(G)
        for a,b in ([(14,20),(14,21)] if mode else [(14,16),(15,17)]):
            for c in [*range(4,14),18,19]:
                assert sum(q[tuple(sorted(e))] for e in combinations((a,b,c),2)) == den
                tests += 1
    return count,tests


if __name__ == "__main__":
    print("conditional root choices:", root_side())
    print("averaged triangle checks, target tests:", *mixed())
