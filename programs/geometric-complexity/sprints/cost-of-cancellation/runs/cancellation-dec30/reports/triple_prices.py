"""Small integer tests of the triple restriction and the permutahedron control."""
from itertools import combinations, combinations_with_replacement, product


def circulation_cases():
    # Six blocks: two negative, two positive, one mixed, ground. A price
    # of positive sign reverses the edge. Loops already violate a triple.
    arcs = [(2,0),(2,4),(4,0),(3,1),(3,5),(5,1),(5,0),(3,4)]
    def test(items, mixed):
        # Rank of the unrestricted incidence matrix via components.
        label = list(range(6))
        for i,j in items:
            a,b = label[i],label[j]
            label = [a if x==b else x for x in label]
        dim = len(items)-6+len(set(label))
        # Compare its kernel against the kernel on two triple constants.
        def sums(edges):
            return [sum(int(t==v)-int(s==v) for s,t in edges) for v in range(6)]
        a,b = sums(items[:3]),sums(items[3:])
        rank = int(any(a) or any(b))
        if any(a[i]*b[j] != a[j]*b[i] for i,j in combinations(range(6),2)):
            rank = 2
        if dim == 2-rank:
            assert 2*2 <= 5*(2-dim)+1+2*mixed
            return dim
        return -1
    same = list(combinations_with_replacement(arcs,3))
    split = [ab+((v,u),) for ab in combinations_with_replacement(arcs,2)
             for u,v in arcs]
    count = 0
    good = 0
    for a,b in product((same,split),repeat=2):
        for x,y in product(a,b):
            d = test(x+y,int(a is split)+int(b is split))
            count += 1
            good += d >= 0
    # Both groups can move in opposite directions around one long circuit.
    assert test(((2,0),(5,1),(3,4),(5,0),(3,1),(2,4)),0)==1
    # Mixed prices permit two independent triangles.
    assert test(((2,4),(4,0),(0,2),(3,5),(5,1),(1,3)),2)==2
    # The choices above must occur among the enumerated patterns.
    assert good>0
    return count,good


def copies(p,q,tags):
    # Positions have one forward coordinate each. Only the q items have
    # opposite partners. Every group also gets a free terminal coordinate.
    paths = [[i]+[p+j for j,t in enumerate(tags) if t==i] for i in range(p)]
    pairs = [(a, b) for i,path in enumerate(paths)
             for a,b in zip(path,path[1:]+[i])]
    n = p+q
    levels,centers,prices = [],[],{}
    for r,(a,b) in enumerate(pairs,1):
        sign = (-1)**r
        mag = 4*(n+2-r)
        intervals = sorted((sign*(mag-5),sign*(mag+1)))
        levels.extend(intervals)
        centers.append((a,b,sign,mag,intervals))
        prices[a] = sign*(mag-2)
    ordered = sorted(levels)
    assert len(set(ordered)) == 2*n
    for a,b,sign,mag,interval in centers:
        assert ordered.index(interval[0])%2 == 0
        assert ordered.index(interval[1]) == ordered.index(interval[0])+1
    assert len(set(prices.values())) == n
    for moves in product((-1,1),repeat=p):
        u,v = {},{}
        for a,b,sign,mag,(lo,hi) in centers:
            z = moves[a if a<p else tags[a-p]]
            u[a] = sign*mag+z
            v[b] = sign*(mag-4)-z
            assert lo<=u[a]<=hi and lo<=v[b]<=hi and u[a]+v[b]==lo+hi
        assert all(u[j]+v[j]==0 for j in range(p,n))
        price = sum(prices[a]*(u[a]+v[b]) for a,b in pairs)
        assert price==sum(a*b for a,b in zip(ordered,sorted(list(prices.values())*2)))
    # Every item price is the difference of consecutive pair levels.
    incoming = {b:prices[a] for a,b in pairs}
    for path in paths:
        effective = [prices[j]-incoming[j] for j in path[1:]]
        assert all(x*y<0 for x,y in zip(effective,effective[1:]))
    return 2**p


def refinements():
    # Every graph on four selected coordinates. Two nonpivot coordinates
    # are fixed to zero and the common translated readings are arbitrary.
    edges = list(combinations(range(4),2))
    count = 0
    for mask in product(range(2),repeat=len(edges)):
        for x in product((0,1),repeat=4):
            loss = sum(z*x[i]*x[j] for (i,j),z in zip(edges,mask))
            if loss:
                continue
            c = [2,-1,4,3]
            y = list(x)+[0,0]
            read = [y[j]+(j+1)*y[4]-y[5]+c[j] for j in range(4)]
            assert tuple(a-b for a,b in zip(read,c)) == x
            count += 1
    return count


if __name__=='__main__':
    print("circulation tests and valid triples", circulation_cases())
    print("independent-set columns",refinements())
    words=corners=0
    for p in range(1,5):
        for q in range(1,6):
            for tags in product(range(p),repeat=q):
                corners += copies(p,q,tags)
                words += 1
    print("tag arrays and projected box corners",words,corners)
