"""Exact small checks for the visible negative-face argument. No numerical LP."""
from itertools import product, combinations
from math import comb


def words(n):
    return product((0, 1), repeat=n)


def chain_price(p, tags, u, y):
    q = len(tags)
    t = sum(u)
    cap = 2 * p * q + 1
    gain = lambda a: sum(max(0, 2*(a-k)+1) for k in tags)
    anchor = sum((gain(a)-gain(a-1)+cap*(a-1))*u[a-1] for a in range(1,p+1))
    pair = cap*comb(t,2) + 2*t*sum(y)
    bonus = sum((1-2*k)*v for k,v in zip(tags,y))
    return pair + bonus - anchor


def chain_tests():
    total = ties = 0
    for p in range(1,5):
        for q in range(1,4):
            for tags in product(range(1,p+1),repeat=q):
                for u in words(p):
                    for y in words(q):
                        val = chain_price(p,tags,u,y)
                        target = tuple(int(k<=sum(u)) for k in tags)
                        assert val<=0
                        assert (val==0)==(list(u)==sorted(u,reverse=True) and y==target)
                        total += 1
                        ties += val==0
    print('chain words, ties',total,ties)


def modes():
    # Two anchor bits and one item per block. Check every mode bit and
    # data count against the global penalty, then the simultaneous price.
    r, p, q = 3, 2, 1
    valid = 0
    for a,b in product(list(words(r)), repeat=2):
        for count in product(range(4),repeat=r):
            cost = (sum(a)-1)**2+(sum(b)-1)**2
            cost += sum(a[j]*b[k] for j in range(r) for k in range(j+1))
            ways = 1
            for j in range(r):
                ways *= sum((count[j]-a[j]-c)**2+(1-b[j])*c==0 for c in range(4))
            legal = sum(a)==sum(b)==1 and a.index(1)<b.index(1) and all(
                b[j] or count[j]==a[j] for j in range(r))
            assert (int(not cost)*ways)==int(legal)
            valid += legal
    assert valid==12
    pairs = [(i,s) for s in range(1,r) for i in range(3*s)]
    checks = ties = 0
    for code in product((1,2), repeat=len(pairs)):
        tag = dict(zip(pairs,code))
        for i,s in pairs:
            for bits in words(3):
                data = [int(j==i) for j in range(9)]
                data[3*s:3*s+3] = bits
                # Sum every within-block contribution and every cross term.
                score=0
                for j in range(3):
                    a,b,y = data[3*j:3*j+3]
                    score += 5*a*b+2*(a+b)*y
                for (ii,j),k in tag.items():
                    a,b,y = data[3*j:3*j+3]
                    score += data[ii]*((1-2*k)*y-(k==1)*a-(5+1+(k==1))*b)
                assert score == chain_price(2,(tag[i,s],),bits[:2],bits[2:])
                if not score:
                    ties += 1
                    for (ii,j),k in tag.items():
                        assert data[ii]*data[3*j+2] == data[ii]*data[3*j+k-1]
                checks += 1
    print("legal modes and counts, simultaneous rows, ties",valid,checks,ties)


def exposure():
    g = 3
    ids = list(combinations(range(g),2))
    kept = []
    # For each chain use lengths a-1 and a, with recovered bit U_a-U_b.
    choices = [(1,3),(2,4),(3,4),(1,2),(2,3),(1,4)]
    for code in words(len(choices)):
        x = []
        for (a,b),bit in zip(choices,code):
            length = a-1+bit
            x.append(int(length>=a)-int(length>=b))
        assert tuple(x)==code
        loss = sum(x[i]*x[j]-2*(x[i]+x[j])*v+3*v for (i,j),v in zip(ids,x[g:]))
        assert loss>=0
        if loss==0:
            kept.append(x)
    assert len(kept)==2**g
    for price in words(g):
        for x in kept:
            j=sum(v*a for v,a in zip(price,x))
            score=j-2*sum(price[a]*price[b]*v for (a,b),v in zip(ids,x[g:]))
            assert 1-score==(1-j)**2
    print("hard words, slack entries",len(kept),len(kept)*2**g)


def visible():
    # Q lives in a base height chart. Some points never win strictly
    # from the edge side. At each boundary row a visible optimizer remains.
    Q = [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,0,1)]
    rows = list(product(range(-2,3),repeat=2))
    val = lambda w,q: w[0]*q[0]+w[1]*q[1]-w[2]*q[2]
    def tops(w):
        m=max(val(w,q) for q in Q)
        return {q for q in Q if val(w,q)==m}
    V = set()
    for w in rows:
        for h in range(1,5):
            T=tops((*w,h))
            if len(T)==1:
                V |= T
    assert len(V)==3
    traces=set()
    for w in rows:
        U=tops((*w,0))
        assert U & V
        traces.add(frozenset(U&V))
    assert len(traces)==7
    print("visible vertices and boundary traces",len(V),len(traces))


if __name__=="__main__":
    chain_tests()
    modes()
    exposure()
    visible()
