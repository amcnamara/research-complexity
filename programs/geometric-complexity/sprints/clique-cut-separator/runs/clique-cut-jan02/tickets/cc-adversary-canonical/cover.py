"""Exact finite controls for cover.md. No solver or numerical fitting."""
from fractions import Fraction
from itertools import combinations, product


def g(n):
    return (n-1)*(n-2)//2


def q(x,y,L):
    return x*y+(1-L)*(3-2*x-2*y)+4*L*(L-1)


def penalty():
    count = 0
    for x,y in product((0,1),repeat=2):
        for a in product((0,1),repeat=3):
            L = sum(a)
            p = q(x,y,L)
            pairs = sum(i*j for i,j in combinations(a,2))
            assert 0 <= p < 32 and p >= abs(1-L-x*y)
            assert (p==0) == (L==1-x*y)
            assert (p==3) == (x==y==L==0)
            assert p == g(x+y+L)+g(x+L)+g(y+L)+5*pairs
            assert p+1-L-x*y == 2*g(x+L)+2*g(y+L)+4*pairs
            count += 1
    print("Local assignments",count)


def ranges():
    # One varying four-cycle with data size reduced to its endpoints.
    R = 3
    D = R*(R-1)
    E = [(0,1),(0,3),(1,2),(2,3)]
    edges = list(combinations(range(4),2))
    base = 2**20
    outer = 2**52
    checked = 0
    offsets = [None]*len(E)
    images = []
    for z in range(7):
        B = dict(zip(edges,[z,4,6-z,6-z,4,z]))
        full = set()
        slices = [set() for _ in E]
        for t in product(range(2),repeat=6):
            x,u,v = t[:4],t[4],t[5]
            true = sum(w*(2*(1-u)*(1-v)+R*(u+v-1)*(x[i]+x[j])+D*x[i]*x[j])
                       for (i,j),w in B.items())
            for L in product(range(4),repeat=4):
                tag = [q(x[i],x[j],l) for l,(i,j) in zip(L,E)]
                high = sum(a*32**i for i,a in enumerate(tag))
                low = true+D*sum(B[i,j]*(1-l-x[i]*x[j]) for l,(i,j) in zip(L,E))
                val = D*base*high + low
                assert abs(low)*2 < D*base and abs(val)*2 < outer
                assert (val == true) if not high else (val > true)
                assert (val+D*base//2)//(D*base)==high
                full.add(val)
                if sorted(tag)==[0,3,3,3]:
                    k = tag.index(0)
                    assert not any(x) and L[k]==1
                    slices[k].add(val+D*B[E[k]])
                checked += 1
        for k,s in enumerate(slices):
            assert s
            if offsets[k] is None:
                offsets[k]=s
            assert s==offsets[k]
        images.append(full)
    pairs = 0
    for i,j in product(range(len(images)),repeat=2):
        assert (images[i] <= images[j]) == (i==j)
        pairs += 1
    print("Readings, tagged translates, containment tests",checked,7*len(E),pairs)


def collisions(R):
    # A denominator of 6R gives mass R to each empty control pattern,
    # and total mass one per singleton, split between two choices.
    n = 3*R
    rows = []
    for i in range(-1,n):
        x = [int(i==j) for j in range(n)]
        l = [(1,0),(0,1),(1,1)] if i==-1 else [(1,0),(0,1)]
        for u,v in l:
            wt = Fraction(1,18*len(l)) if i==-1 else Fraction(1,36*n)
            for a,b in product(range(3),repeat=2):
                rows.append((x+[u,v]+[int(j==k) for j in (a,b) for k in range(3)]+[0],wt))
    assert sum(w for _,w in rows) == 1
    tests = 0
    for i,j in combinations(range(len(rows[0][0])),2):
        eq = sum(w for t,w in rows if t[i]==t[j])
        assert min(eq,1-eq)>=Fraction(1,6*R)
        tests += 2
    k = R*R
    assert 2**R * Fraction(6*R-1,6*R)**(6*(k-1)) < 1
    print("Mask size, nontrivial literal restrictions",R,tests)


if __name__ == "__main__":
    penalty()
    ranges()
    for R in (3,4,6,8,12):
        collisions(R)
