"""Exact controls for the nested support and coupled height tests."""
from itertools import combinations, product, permutations


def primary(s):
    # Verify the outside words and order on every code.
    labels = tuple(range(s))
    edges = list(combinations(labels,2))
    words = [set(i for i,x in enumerate(z) if x) for z in product(range(2),repeat=s)]
    steps = 0
    for order in permutations(labels):
        def score(word):
            return sum(1<<j for j,i in enumerate(order) if i in word)
        pairs = sorted(edges,key=score,reverse=True)
        for r,xy in enumerate(pairs[:-1],start=1):
            kept = [x for x in words if -(len(x)-2)**2
                    -sum(set(e)<=x for e in pairs[:r]) == 0]
            assert len(kept)==len(edges)-r
            assert all(score(x)+1<=score(xy) for x in kept)
            steps += 1
    return steps


def support(s,f,m):
    # Enumerate 0/1 t on outside and free pairs. All crossings have
    # t=1. Optimize u by sign. Test the exact difference from each deletion.
    outside = list(combinations(range(s),2))
    free = list(combinations(range(f),2))
    pairs = outside + free
    tests = 0
    states = []
    for r in range(len(outside)):
        keep = []
        for bits in product(range(2),repeat=len(pairs)):
            primary = sum((-2-int(i<r)+2)*b for i,b in enumerate(bits[:len(outside)]))
            if primary == 0:
                keep.append((bits[len(outside):],s*f+sum(bits)))
        states.append(keep)
    for z in product(range(-2,3),repeat=len(free)):
        total = sum(max(0,c) for c in z)
        h = [max(sum(i*j for i,j in zip(y,z,strict=True))+m*cnt*total
                 for y,cnt in keep) for keep in states]
        for prev,curr in zip(h,h[1:]):
            assert prev-curr == m*total
            assert prev-curr >= m*(total-max(0,*z))
            tests += 1
    return tests


def threshold(s,f,m):
    # Quarter-grid singles. Multiply all linear scores by 4.
    pairs = list(combinations(range(s),2))
    tests = 0
    for signs in product((1,2),repeat=len(pairs)):
        h = []
        for sign in (-1,0,1):
            values = []
            for y in product(range(5),repeat=s):
                def price(z):
                    return sum(t*(2*min(z[i],z[j])-z[i]-z[j])
                               for (i,j),t in zip(pairs,signs))+sign*z[0]
                a = price(y)
                assert a==sum(price([int(x>=k) for x in y]) for k in range(1,5))
                if a==4*max(sign,0):
                    assert len(set(y))==1 and (not sign or y[0]==4*int(sign>0))
                    values.append(2*m*(sum(min(i,4-i) for i in y)+2*f))
                tests += 1
            h.append(max(values))
        assert h[1]-h[0]==h[1]-h[2]==4*m*s
    return tests


def repeated():
    count = 0
    vectors = list(product(range(3),repeat=2))
    for b,x,y,z in product(vectors, repeat=4):
        raw = [sum(b)-sum(v) for v in (x,y,z)]
        decr = [[max(0,r-s) for r,s in zip(b,v)] for v in (x,y,z)]
        extra = sum(map(sum,decr))-sum(map(max,zip(*decr)))
        assert extra>=sum(raw)-sum(b)
        count += 1
    return count


def endpoints(n,s,m):
    labels = range(n)
    edges = list(combinations(labels,2))
    count = 0
    for b in combinations(labels,s):
        h = b[0]
        free = set(labels)-set(b)
        # Coordinates multiplied by three. First body takes all t=1 and
        # u=M*N, second body all y=v=1. Target is one on the free labels.
        base = {e:3*(1+m*len(edges)+1+int(set(e)<=free)) for e in edges}
        assert h not in free
        for i,j in combinations(combinations(sorted(free),2),2):
            sums = [{e:v+3*m*int(e==c) for e,v in base.items()} for c in (None,i,j)]
            assert all(len({S[e] for S in sums})==1 for e in combinations(b,2))
            support = 3*(2*(1+m*len(edges)+1+1)+m)
            assert [support-S[i]-S[j] for S in sums] == [3*m,0,0]
            assert sum(abs(sums[1][e]-sums[2][e]) for e in (i,j))==6*m
            count += 1
    return count


if __name__ == "__main__":
    print("ordered deletions",primary(5))
    print("support drops",support(4,3,7))
    print("threshold identities",threshold(4,3,7))
    print("repeated mass tests", repeated())
    print("endpoint conflicts",endpoints(8,4,7))
