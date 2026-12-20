"""R=2 binary control. Realize atoms by integer seed counts and condition directly."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

m = 4
K = 2**m
M = m**4
D = (M*K)**2


def char(x,s):
    return (-1)**((x&s).bit_count())


def xi(s,j,positive=False):
    # Each atom is a uniform multiset. Off-diagonal elementary moves
    # cost four midpoint copies and two of each endpoint, prior to lifting.
    k = K>>j
    alpha = [char(x,s)*(2*z-1) for x,z in product(range(k),range(2))]
    v = Counter()
    for i,l in combinations(range(2*k),2):
        w = (K//k)**2
        if not positive:
            w *= -alpha[i]*alpha[l]
        v[i,l] += 4*w
        for a in [i,l]:
            v[a,] += (2 if positive else -2)*w
    return v


def atoms(s,positive=False):
    v = xi(s,0,positive)
    for j in range(1,m+1):
        pad = 2*(K>>j)
        for a,w in xi(s,j,positive).items():
            assert w%2==0
            h = w//2
            # Half of the correction at depth j. Contributions at t=0,
            # t=1/2 and t=1 are weighted by -3,4,-1.
            v[pad,] += (3 if positive else -3)*h
            v[a+(pad,)*len(a)] += 4*h
            v[a] += (1 if positive else -1)*h
    return v


def groups(d,j):
    # At cut j a prefix of multiplicity c gets weight c/len(atom),
    # then the two suffixes are i.i.d. from that prefix.
    totals = defaultdict(F)
    k = 2*(K>>j)
    for atom,w in d.items():
        if w:
            fibers = defaultdict(list)
            for y in atom:
                prefix,rest = divmod(y,k)
                fibers[prefix].append(rest)
            for f in fibers.values():
                for a,b in product(f,repeat=2):
                    totals[a,b] += F(w,len(atom)*len(f))
    return totals


def check():
    envelope = atoms(0,True)
    count = 1 << (sum(envelope.values())-1).bit_length()
    assert count < D
    envelope[0,] += count-sum(envelope.values())
    ref = [groups(envelope,j) for j in range(m+1)]
    tested = 0
    for s in range(1,K):
        adjusted = envelope.copy()
        adjusted.update(atoms(s))
        assert adjusted.total()==count and min(adjusted.values())>=0
        for j in range(m+1):
            k = K>>j
            actual = groups(adjusted,j)
            naive = groups(xi(s,0),j)
            for a,b in product(range(2*k),repeat=2):
                def row(y,sign):
                    gate = 1+sign*char(y//2,s)
                    return gate if y%2 else M-gate
                target = row(a,0)*row(b,0)*(K//k)**2
                common = sum(row(a,t)*row(b,t) for t in (-1,1))*(K//k)**2//2
                assert actual[a,b]+common==ref[j][a,b]+target
                assert naive[a,b]*(1<<j)==target-common
                assert target != common
                tested += 1
    print("seed bits, h, cut cells",count.bit_length()-1,F(count,D+count),tested)


def derivative():
    for R in range(2,21):
        weights = [F((-1)**(i-1)*R*comb(R,i),i) for i in range(1,R+1)]
        weights.insert(0,-sum(weights))
        # Compare on Bernstein polynomials, which include mixed branch histories.
        for j in range(R+1):
            d = sum(w*comb(R,j)*F(i,R)**j*(1-F(i,R))**(R-j)
                    for i,w in enumerate(weights))
            assert d == (-R if j==0 else R if j==1 else 0)
    print("Bernstein test through order 20")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    check()
    derivative()
