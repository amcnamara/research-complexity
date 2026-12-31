"""Small exact checks of the prescribed path, including nonzero old-edge controls."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

from alignment import dot

m, k, d, t = 4, 2, 12, 2
r = m+k
indices = range(r)
powers = range(m)
nodes = range(1,r+1)
scale = [sum(x**p for x in nodes) for p in powers]
M = [[F(x**p,scale[p]) for x in nodes] for p in powers]
K = [[(-1)**i * comb(r-1,i)*(i+1)**p for p in range(k)] for i in indices]
P = [{0,1,2},{3,4,5}]
V = [{6},{7}]


def lagrange(i):
    if i >= m:
        return [0]*m
    coeff = [F(1)]
    for z in range(1,m+1):
        if z == i+1:
            continue
        coeff = [(b-z*a)/(i+1-z) for a,b in zip(coeff+[0],[0]+coeff,strict=True)]
    return [x*y for x,y in zip(coeff,scale,strict=True)]


L = [lagrange(i) for i in indices]


def det(a):
    # Small alternating determinants, with no normal equations.
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j*x*det([b[:j]+b[j+1:] for b in a[1:]])
               for j,x in enumerate(a[0]) if x)


def noise(i,q):
    return K[i][0]+q*K[i][1]


def algebra():
    assert all(sum(row) == 1 and min(row)>0 for row in M)
    for p, j in product(powers,range(r)):
        combined = [(L[i]+K[i])[j] for i in indices]
        assert dot(M[p],combined) == (p == j)
    assert det([L[i]+K[i] for i in indices])
    for cols in combinations(indices,m):
        assert det([[row[i] for i in cols] for row in M])
    # Four noise coordinates. After deleting any two, bound every inverse
    # on any pair of selected frame positions by its max absolute row sum.
    bound = F(0)
    for i,j in combinations(indices,k):
        for q,s in combinations(range(1,5),k):
            a,b,c,e = noise(i,q),noise(j,q),noise(i,s),noise(j,s)
            bound = max(bound,F(max(abs(e)+abs(b),abs(c)+abs(a)),abs(a*e-b*c)))
    ld = max(abs(x) for row in L for x in row)
    amp = 1+int(12*k*bound*ld)
    assert k*bound*ld/(4*amp) < F(1,12)
    U = 2**d.bit_length()-1
    cap = m*ld*(d+U+1)**2+amp*4*m*max(abs(noise(i,q)) for i,q in product(indices,range(1,5)))
    J = 2*cap+4/min(min(row) for row in M)
    assert min(min(row) for row in M)*(J-cap)/2 >= 1
    return amp,J


def read(P0,X,y,u):
    z = len(P0 & X)-u
    return [z*(z+1)//2 - z*(j in y) for j in powers]


def slots(h,X,y,u,amp):
    readings = read(P[h],X,y,u)
    return [dot(L[i],readings)+amp*len(y)*sum(noise(i,q)
                  for q in range(1,5) if q+7 in X) for i in indices]


def all_costs(amp,J):
    n = 0
    for h, bits, mask, u in product(range(t),range(16),range(1<<m),[0,3,15]):
        X = {j for j in range(3) if bits>>j & 1}
        if bits & 8:
            X.update([8,10,11])
        y = {j for j in powers if mask>>j & 1}
        cost = read(P[h],X,y,u)
        s = slots(h,X,y,u,amp)
        plus = [J+x for x in s]
        minus = [J-x for x in s]
        assert min(plus+minus)>0
        for j in powers:
            assert dot(M[j],plus) == J+cost[j]
            assert (dot(M[j],plus)+dot(M[j],minus))/2 == J
            n += 2
    print(n, "direct and balanced payments")


def mixed_and_edges(amp,J):
    count = cuts = 0
    for h in range(t):
        def col(X,y):
            return slots(h,X,y,len(V[h]&X),amp)
        stacked = []
        for j,i in product(powers,range(d)):
            a,b,c,e = col({i},{j}),col({i},set()),col(set(),{j}),col(set(),set())
            v = [a[z]-b[z]-c[z]+e[z] for z in indices]
            for z in indices:
                expected = ((i in V[h])-(i in P[h]))*L[z][j]
                if i >= 8:
                    expected += amp*noise(z,i-7)
                assert expected == v[z]
                count += 1
            for p in powers:
                assert dot(M[p],v) == (((i in V[h])-(i in P[h]))*(p == j))
            if i == min(P[h]):
                stacked.append(v)
            if j == m-1 and i in (8,9):
                stacked.append(v)
        assert len(stacked) == r and det(stacked)
        # At least one private signal coordinate survives any two axes.
        for axes in combinations(range(d),k):
            assert P[h]-P[1-h]-V[h]-set(axes)
        # One disjoint family for each source, every recipient revisited.
        anchor = min(P[h])
        agreement = sorted(set(range(d))-(P[h]^V[h]))
        for p in powers:
            ids = ([('frame',i) for i in indices]+[('box',i) for i in P[h]^V[h]]
                   +[('toggle',i) for i in P[h]-V[h]])
            totals = dict.fromkeys(ids,0)
            seen = {frozenset(P[h]),frozenset(V[h])}
            for tag in range(1,1<<len(agreement)):
                F0 = {i for q,i in enumerate(agreement) if tag>>q & 1}
                A,Y = frozenset(P[h]^F0),frozenset(V[h]^F0)
                assert A not in seen and Y not in seen and anchor in A-Y
                seen.update((A,Y))
                name,i = ids[(tag-1)%len(ids)]
                if name == 'frame':
                    assert M[p][i]*J/4 >= 1
                elif name == 'box':
                    assert i in A^Y
                else:
                    assert i in A-Y
                totals[name,i] += 1
                cuts += 1
            assert min(totals.values()) == 255//len(ids)
    print(count, "mixed entries and", cuts, "off-path allocations")


def matching_cover():
    # Greedy maximal matching on ordered pairs, masks shared across both sides.
    edges = [(i,j) for i,j in product(range(4),repeat=2) if i != j]
    for key in range(1<<len(edges)):
        used = set()
        active = [e for i,e in enumerate(edges) if key>>i & 1]
        for x,y in active:
            if x not in used and y not in used:
                used.update((x,y))
        assert all(x in used or y in used for x,y in active)
    print(1<<len(edges), "directed edge sets covered by matching endpoints")


if __name__ == "__main__":
    gain,anchor_length = algebra()
    all_costs(gain,anchor_length)
    mixed_and_edges(gain,anchor_length)
    matching_cover()
