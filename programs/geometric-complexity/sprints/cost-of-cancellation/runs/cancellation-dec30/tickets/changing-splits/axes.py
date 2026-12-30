"""One-coordinate control on C5+C5 and C5 plus a coordinate cube."""
from collections import Counter,defaultdict
from itertools import product, combinations


def run(n):
    axes = [(i,i) for i in range(n)]+list(combinations(range(n),2))
    words = [tuple(x[i]*x[j] for i,j in axes) for x in product(range(2),repeat=n)]
    d = len(axes)
    L = 5
    owner = {}
    returns = {}
    for c in range(d):
        for sign in (-1,1):
            best = [x for x in words if x[c]==int(sign>0)]
            rstar = tuple(2*t for t in best[0])
            for q in best:
                for p in words:
                    if p[c]==q[c]:
                        continue
                    point = tuple(a+b+sign*(L+1)*int(j==c)
                                  for j,(a,b) in enumerate(zip(p,q)))
                    u = tuple(a-b for a,b in zip(point,rstar))
                    assert u[c]==sign*L and max(map(abs,u))==L
                    assert owner.setdefault(point,(c,sign))==(c,sign)
                    assert returns.setdefault(point,u)==u
    edges = 0
    for split in combinations(range(n),3):
        coords = [i for i,e in enumerate(axes) if set(split).issuperset(e)]
        groups = defaultdict(list)
        for point,(c,sign) in owner.items():
            if c in coords:
                groups[tuple(point[i] for i in coords)].append(point)
        for group in groups.values():
            for a,b in combinations(group,2):
                assert owner[a]==owner[b]
                assert all(x-y==u-v for x,y,u,v in zip(a,b,returns[a],returns[b]))
                edges += 1

    # With the unit cube instead, each complementary pair has the
    # same old total and opposite bit at the witnessing coordinate.
    mixed = 0
    for c in range(d):
        for sign in (-1,1):
            sums = Counter()
            for p in words:
                if p[c]==int(sign>0):
                    continue
                q = tuple(1-u for u in p)
                assert q[c]==int(sign>0)
                sums[tuple(a+b+sign*(L+1)*int(j==c)
                           for j,(a,b) in enumerate(zip(p,q)))] += 1
            assert len(sums)==1 and min(sums.values())>=2
            mixed += 1

    def both(prices):
        cube = L*sum(map(abs,prices))
        axis = (L+1)*prices[0]
        assert axis>cube and all(axis>(L+1)*abs(t) for t in prices[1:])
        values = [sum(x*y for x,y in zip(w,prices)) for w in words]
        return {w for w,v in zip(words,values) if v==max(values)}
    a = [1]+[0]*(d-1)
    b = [int(i in (0,2,3)) for i in range(n)]
    b = tuple(b[i]*b[j] for i,j in axes)
    for power in range(1,33):
        winners = both([L+2**power,1]+[0]*(d-2))
        assert all(x[0]==x[1]==1 for x in winners)
    row = [2*L+2,0,-1]+[0]*(d-3)
    row[axes.index((2,3))] = 1
    assert {tuple(a),b} <= both(row)
    assert sum(abs(x-y)*abs(w) for x,y,w in zip(a,b,row))==2
    print("sums, pairs, cube collisions",len(owner),edges,mixed)


if __name__=="__main__":
    run(5)
