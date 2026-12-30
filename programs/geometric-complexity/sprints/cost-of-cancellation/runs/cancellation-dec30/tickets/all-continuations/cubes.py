"""Exact small binary checks. No search for supporting hyperplanes is needed."""
from itertools import product
from readout import rank


def data(s,t):
    pairs = list(product(range(s),repeat=2))
    labels = list(range(2*s))
    flags = list(product(range(2),repeat=t))
    words = [(i,j,x) for i,j in pairs for x in flags]
    def chart(i,j,x):
        return [int((i,j)==p) for p in pairs[:-1]]+[
            int(a in (i,j+s))*bit for bit in x for a in labels[:-1]]
    points = [[1]+chart(*w) for w in words]
    return pairs, labels, words, points


def row(S,i,j,b,s):
    return int(i in S and j+s not in S)*(1-b)+int(i not in S and j+s in S)*b


def faces(s,t,q):
    pairs,labels,words,pts = data(s,t)
    D = s*s-1+t*(2*s-1)
    assert rank(pts) == D+1
    maps = [x for x in product(range(q),repeat=s) if len(set(x))==q]
    seen = set()
    for levels in product([x+y for x,y in product(maps,repeat=2)],repeat=t):
        ids = tuple(a for a,(i,j,x) in enumerate(words) if all(
            bit*(l[i]-l[j+s]) == max(0,l[i]-l[j+s]) for bit,l in zip(x,levels)))
        assert ids not in seen
        seen.add(ids)
        assert rank([pts[a] for a in ids]) == D+1-(q-1)*t
    assert len(seen)==len(maps)**(2*t)
    facets = set()
    for mask in product(range(2),repeat=2*s):
        if len(set(mask[:s]))!=2 or len(set(mask[s:]))!=2:
            continue
        S = [a for a in labels if mask[a]]
        for k in range(t):
            ids = tuple(a for a,(i,j,x) in enumerate(words) if not row(S,i,j,x[k],s))
            assert rank([pts[a] for a in ids]) == D
            facets.add(ids)
    assert len(facets)==t*(2**s-2)**2
    print(s,t,q,"faces",len(seen),"cut facets",len(facets))


def certificates(s,t):
    pairs,labels,words,pts = data(s,t)
    subsets = [[i for i in labels if m>>i&1] for m in range(1,2**(2*s)-1)]
    vertex_prices = [v[1:] for v in pts]
    def test(A,levels):
        def diff(i,j,k):
            return levels[k][i]-levels[k][s+j]
        B = {p:A[p]+sum(max(0,diff(*p,k)) for k in range(t)) for p in pairs}
        h = max(B.values())
        mult = {(k,tuple(S)):max(0,min(l[i] for i in S)-max(l[i] for i in labels if i not in S))
                for k,l in enumerate(levels) for S in subsets}
        eta = {p:max(0,min([B[p]-max(B[c] for c in pairs if c!=p)]
                    +[abs(diff(*p,k)) for k in range(t)])) for p in pairs}
        tau = sum(eta.values())
        chosen = {p:tuple(min(eta[p],max(0,diff(*p,k))) for k in range(t)) for p in pairs}
        winners = []
        for idx,(i,j,x) in enumerate(words):
            slack = h-A[i,j]-sum(a*diff(i,j,k) for k,a in enumerate(x))
            assert slack == h-B[i,j]+sum(lam*row(S,i,j,x[k],s) for (k,S),lam in mult.items())
            if slack == 0:
                winners.append(idx)
        assert bool(tau)==(len(winners)==1)
        if tau:
            a = winners[0]
            scaled = [eta[p] for p in pairs[:-1]]+[
                sum(chosen[i,j][k] for i,j in pairs if u in (i,s+j))
                for k in range(t) for u in labels[:-1]]
            assert scaled==[tau*x for x in vertex_prices[a]]
            i,j,x = words[a]
            # The winner's slack is the incoming coefficient at each mask.
            for (k,S),lam in mult.items():
                f = row(S,i,j,x[k],s)
                assert max(0,lam-tau*f)==lam and (not f or lam-tau*f<0)
            assert all(not eta[p] or h==B[p] for p in pairs)
        return bool(tau)
    trials = unique = 0
    for levels in product(list(product((-1,0,1),repeat=2*s-1)),repeat=t):
        unique += test({p:i%3-1 for i,p in enumerate(pairs)},[l+(0,) for l in levels])
        trials += 1
    for i,j,x in words:
        levels = [tuple([2*bit-1]*s+[0]*s) for bit in x]
        assert test({p:int(p==(i,j)) for p in pairs},levels)
    print("certificate trials",trials,"unique",unique,"forced vertices",len(words))


if __name__ == "__main__":
    faces(2,2,2)
    faces(3,1,2)
    faces(3,1,3)
    certificates(2,2)
    certificates(3,1)
