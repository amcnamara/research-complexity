"""Exact controls for price chords in the fixed-zero family. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from random import Random

rng = Random(1457)


def exps(k):
    p = [(2*k*k+1)*i + i*i for i in range(k)]
    assert len({a+b for a,b in combinations_with_replacement(p, 2)}) == k*(k+1)//2
    return p


def scale(x, e, base):
    for i in range(e.bit_length()):
        if (e >> i) & 1:
            x *= base**(1 << i)
    return x


def edits(S, k):
    x = frozenset()
    for y, c in S:
        assert len(y) == k//3
        steps = [(j, -1) for j in sorted(x-y)] + [(j, 1) for j in sorted(y-x)]
        assert steps
        for i, (j, sign) in enumerate(steps):
            yield j, sign, (c if i == len(steps)-1 else 0)
        x = y


def path_test():
    total = 0
    for k in (6,9):
        E = exps(k)
        for _ in range(30):
            M, H = k*k, 128
            B = 4*H*(M*M+1)+5
            masks = rng.sample(list(map(frozenset, combinations(range(k), k//3))), k)
            cuts = [0]+sorted(rng.sample(range(1,H), k-1))+[H]
            weights = [b-a for a,b in zip(cuts,cuts[1:])]
            data = list(zip(masks, weights))
            C = [[sum(c for s,c in data if i in s and j in s)
                  for i in range(k)] for j in range(k)]
            assert sum(C[i][i] for i in range(k)) == H*(k//3)
            v = square = check = mass = 0
            steps = list(edits(data,k))
            assert len(steps) <= M
            for j, sign, c in steps:
                prev = v
                mass += sign
                v += sign*scale(1,E[j],B)
                square += sign*scale(prev+v,E[j],B)
                assert c*(mass-k//3) == 0
                assert square == v*v
                check += c*square
                total += 1
            assert check == sum(C[i][j]*B**(E[i]+E[j])
                                for i in range(k) for j in range(k))
    print("weighted paths, individual edits",60,total)


def bad_test():
    # Nonbinary walks with signed mass r must overshoot trace r.
    bad = good = 0
    for X in product(range(-2,4),repeat=6):
        if sum(X)!=2:
            continue
        trace = sum(x*x for x in X)
        if set(X) <= {0,1}:
            assert trace==2
            good += 1
        else:
            assert trace>=4
            bad += 1
    print("trace rejections, valid masks",bad,good)


def chord_test():
    k, H = 9, 16
    e = list(combinations(range(k),2))
    bins = 1 << H.bit_length()
    delta = F(1,1 << 80)
    def point(masks):
        return tuple(sum(i in x and j in x for x in masks) for i,j in e)
    def key(X):
        return F(sum(q*bins**i for i,q in enumerate(X)), H*bins**len(e))
    def tent(x,a):
        for _ in range(a):
            x = 2*min(x,1-x)
        return x
    # Disjoint halves of an octahedron have the same pair readings.
    even, odd = [], []
    for z in product((0,1),repeat=3):
        (even if sum(z)%2==0 else odd).append({2*i+q for i,q in enumerate(z)})
    assert point(even) == point(odd)
    num = 0
    for _ in range(50):
        # Preserve every singleton by a switch in one atom pair.
        data = [set(rng.sample(range(k),3)) for _ in range(H-2)]
        A = point(data+[{0,1,2},{3,4,5}])
        C = point(data+[{0,1,3},{2,4,5}])
        for i in range(k):
            assert sum(a-c for a,c,f in zip(A,C,e) if i in f)==0
        x,y = sorted((key(A),key(C)))
        assert y-x>=F(1,H*bins**len(e))
        a = 4 + H.bit_length()*(len(e)+1)+80
        assert tent(x,a)==tent(y,a)==0
        for low in (0,F(1,2),1-delta):
            lo, hi = x+(y-x)*low, x+(y-x)*(low+delta)
            m = int(lo*(1<<a))+1
            assert lo*(1<<a)<m<m+1<hi*(1<<a)
            b = 2048
            J = rng.randrange(1<<b)
            for v in (1,2,3):
                t = F(4*J+v,4<<b)
                z = (m+(1-t if m%2 else t))/(1<<a)
                assert lo<z<hi and tent(z,a)==t
                num += 1
    print("fixed-single chord checks, coincident pairs excluded",num,1)


def patterns():
    t,u=3,4
    perms=list(permutations(range(1,t+1)))
    signatures=set()
    for P in product(perms,repeat=u):
        flags=[]
        for a in range(t):
            for l in range(1,t):
                bits=[j[a]<=l for j in P]
                for i in range(u):
                    for e in range(1,t):
                        h=int(bits[i])+int(l<e)+int(e<P[i][a])
                        assert h in (1,2)
                        if e==l:
                            assert (not bits[i])+(e<P[i][a]) in (0,2)
                flags.extend(bits)
        signatures.add(tuple(flags))
    assert len(signatures)==len(perms)**u
    print("distinct threshold signatures",len(signatures))


if __name__=="__main__":
    path_test()
    bad_test()
    chord_test()
    patterns()
