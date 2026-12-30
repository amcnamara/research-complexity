"""Finite private-block and tie checks. Scores and coordinates in integer units."""
from itertools import combinations, product


def matchings(b):
    for m in product(range(-1,b),repeat=b):
        if len(set(m)-{-1})==sum(k>=0 for k in m):
            yield m


def mc_three():
    edges = list(combinations(range(3),2))
    for t in product((0,2),repeat=3):
        yield t, tuple(t[i]*t[j]//2 for i,j in edges)
    for z in product((0,1),repeat=3):
        if sum(z)%2==0:
            yield (1,1,1),z


def primary():
    b = 3
    M = 1024
    price = 4*b*b*M
    rows = list(matchings(b))
    words = incidence = 0
    for m in rows:
        X = [[M+(a+j)%2 for j in range(b)] for a in range(b)]
        def score(i,l,r):
            return 2*price+sum(X[a][j]*(
                l[a]*r[j]//2 - (m[i]!=a)*l[a] - (m[i]==a)*r[j])
                for a,j in product(range(b),repeat=2))
        zeros,ones=(0,)*3,(2,)*3
        given = set()
        for i,k in enumerate(m):
            S = tuple(2*int(a==k) for a in range(b))
            given.add((i,zeros,zeros))
            for u,z in mc_three():
                assert all(max(0,u[a]+u[c]-2)<=v<=min(u[a],u[c])
                           for (a,c),v in zip(combinations(range(3),2),z))
                # At one selector the overlap upper bound is just the minimum.
                for l,r in [(S,u)]+([(u,ones)] if k<0 or u[k]==2 else []):
                    assert score(i,l,r)==2*price
                    if 1 not in u:
                        given.add((i,l,r))
                    incidence += 1
        actual=set()
        for y,l,r in product(product((0,2),repeat=3),repeat=3):
            a=sum(y)//2
            val=2*price*(2*a-a*a)
            val+=sum(X[v][j]*l[v]*r[j]//2 for v,j in product(range(b),repeat=2))
            for i,s in enumerate(y):
                if s:
                    val+=score(i,l,r)-2*price-sum(
                        X[v][j]*l[v]*r[j]//2 for v,j in product(range(b),repeat=2))
            if val == 2*price:
                assert a==1
                actual.add((y.index(2),l,r))
            else:
                assert val <= 2*price-2*M
        assert actual==given
        words+=len(actual)
    print(len(rows),"partial matches",words,"true incidences",incidence,"free-side checks")


def projections():
    # Every nonempty subset of {0,1}^3, arbitrary correlations between ties.
    d=3
    cube=list(product((0,1),repeat=d))
    tests=0
    for mask in range(1,1<<len(cube)):
        A=[a for k,a in enumerate(cube) if mask>>k&1]
        r=min(k for k in range(d+1) if any(
            len({tuple(a[i] for i in I) for a in A})==len(A)
            for I in combinations(range(d),k)))
        for p in range(2,6):
            for l in range(1,p+1):
                hit=sum(any(all((u<=l if bit else u>=l) for u,bit in zip(x,a)) for a in A)
                        for x in product(range(1,p+1),repeat=d))
                assert hit <= (p+1)**r * max(l,p+1-l)**(d-r)
                tests+=1
    print(tests,"ambiguous orientation bounds")


if __name__=="__main__":
    primary()
    projections()
