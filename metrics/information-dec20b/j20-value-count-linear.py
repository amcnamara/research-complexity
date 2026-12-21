"""Count/subset equality, exact circuit, split ranks and numerical tilted scores."""
from collections import Counter
from itertools import combinations, product
from math import exp
from random import Random


def sign(x, h):
    return 1-2*((sum(x[:h])+sum(x[j]*x[j+1]*x[j+2]
                                for j in range(h,len(x)-2,3)))%2)


def observe(w):
    return tuple(w[j]+w[j+1] for j in range(0,len(w)-1,2))+w[2*(len(w)//2):]


def orientations(w):
    return tuple(w[j] for j in range(0,len(w)-1,2) if w[j]+w[j+1]==1)


def small(n, k):
    # Use a nonvacuous family at small n, with h=k+1 masks and
    # a triple whenever h+3 mixed pairs exist.
    h = k+1
    weights, sampler = {}, Counter()
    for w in product((0,1), repeat=n):
        x = orientations(w)
        if len(x) < h+3:
            weights[w] = 2
            sampler[w] += 4
            continue
        weights[w] = 2+sign(x,h)
        pos = next(i for i in range(0,n-1,2) if w[i]+w[i+1]==1)
        for flip in range(4):
            v = list(w)
            if (sign(x,h)==1) != (flip!=0):
                v[pos],v[pos+1] = v[pos+1],v[pos]
            sampler[tuple(v)] += 1
    assert all(sampler[w] == 2*weights[w] for w in weights)
    checked = 0
    for indices in combinations(range(n), k):
        diff = Counter()
        for w,v in weights.items():
            if v!=2:
                diff[observe(w), tuple(w[j] for j in indices)] += v-2
        assert not any(diff.values())
        checked += 1
    print(n, "observations", checked, "words", len(weights))


def masks(m, h):
    n = 3*m+h
    words = list(product((0,1), repeat=n))
    def xor(a,b):
        return tuple(i^j for i,j in zip(a,b))
    rng = Random(1977)
    coeff = {(i,j):rng.randrange(-5,6) for i in range(n)
             for j in range(i,n)}
    score = {w:sum(w[i]*w[j]*v for (i,j),v in coeff.items()) for w in words}
    for s in words:
        r = sum(sum(s[j:j+3])==2 for j in range(h,n,3))
        def mask(x,bit):
            return tuple(i if z==bit else 0 for z,i in zip(s,x))
        rows = {}
        for w in words:
            a,b = mask(w,0),mask(w,1)
            assert score[w]+score[xor(w,s)] + score[words[0]]+score[s] == (
                score[a]+score[xor(a,s)]+score[b]+score[xor(b,s)])
            rows.setdefault(a,[]).append(sign(w,h)*sign(xor(w,s),h))
        # Distinct rows up to sign are orthogonal.
        unique = {tuple(z*t[0] for z in t) for t in rows.values()}
        assert len(unique)==2**r
        assert all(sum(x*y for x,y in zip(a,b))==0
                   for a,b in combinations(unique,2))
    count = 0
    for scale in (0,.1,.3,1,3):
        q = {w:exp(scale*(score[w]-max(score.values()))) for w in words}
        z = sum(q.values())
        for t in (.01,.05,.125,.25,.5):
            val = sum(sign(w,h)*(v/z)**(1-t) for w,v in q.items())/len(q)**t
            assert abs(val) <= (13/16)**(t*m/2)+1e-11
            count += 1
    print(len(words), "masks", count, "scores")


if __name__ == "__main__":
    small(10,1)
    small(13,2)
    masks(1,2)
    masks(2,1)
