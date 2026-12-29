"""Check repeated restrictions and widths after eliminating the rigid columns."""
from collections import Counter
from itertools import combinations, product
from math import exp, log

out = Counter()


def values(axes):
    result = {0}
    for d in axes:
        if d not in result:
            result |= {x ^ d for x in result}
    return result


def separated(menu, n, S):
    current = [set(opts) for opts in menu]
    sequence = []
    # S is spanned by the first n units.
    for step in range(3):
        images = [values(D) for D in current]
        sequence.append(images)
        survivors = []
        for i,opts in enumerate(current):
            other = values(set(S).union(*(current[:i]+current[i+1:])))
            survivors.append(opts & other)
        current = survivors
    return sequence


def check(n, edges, translations=False):
    S = [1<<i for i in range(n)]
    c = [1<<(n+i) for i in range(n)]
    menu = [[0,b,b^a] for a,b in zip(S,c)]
    pure = [[] for _ in range(n)]
    axis = []
    for j,(u,v) in enumerate(edges):
        b = 1<<(2*n+j)
        axis.append(b)
        menu[u] += [b,b^c[u]]
        menu[v].append(b^c[v])
        pure[u].append(b)
    first,second,third = separated(menu,n,S)
    for i in range(n):
        assert second[i] == values(pure[i]) and third[i] == {0}
        assert S[i] in first[i]
    out['graphs'] += 1
    for mask in range(1,2**n-1):
        left = [i for i in range(n) if mask>>i&1]
        right = [i for i in range(n) if i not in left]
        shared = [b for b,(u,v) in zip(axis,edges) if (u in left)!=(v in left)]
        U = values(set().union(*(first[i] for i in left)))
        V = values(set().union(*(first[i] for i in right)))
        assert U & V == values(shared)
        out['cuts'] += 1
    for d in product(*menu):
        assert len(values(list(d)+S)) == (1<<(n+sum(bool(v) for v in d)))
        out['layouts'] += 1
        if not translations:
            continue
        # Translate all blocks. Try every attainable target by
        # choosing its old switch and optional coefficients.
        for perm in range(1<<n):
            for flips in product(*[{0,v} for v in d]):
                lists = []
                t = perm
                for i,(v,f) in enumerate(zip(d,flips)):
                    shift = (i+3)*13 ^ perm
                    lists.append({shift,shift^v})
                    t ^= f ^ shift
                for D in [first,second,third]:
                    q = []
                    for X,L in zip(lists,D):
                        reps = {min(x^b for b in L) for x in X}
                        assert len(reps) == 1
                        q.append(reps.pop())
                    diff = t
                    for a in q:
                        diff ^= a
                    if D is third:
                        assert perm == diff
                        out['translated targets'] += 1
                        break
                    nxt = []
                    for i,X in enumerate(lists):
                        other = values(set(S).union(*(D[:i]+D[i+1:])))
                        nxt.append({x for x in X if x^q[i]^diff in other})
                    lists = nxt


def margins():
    for mass, walks, mult, lower, retained in [
            (1/4096,2**14,1,3.9,.75), (.05,96,2,9,4)]:
        p = mass*(1-mass)
        assert mult*walks*(p-p**.5/4096) > lower
        assert (lower-retained)**2 / (2*lower) > log(2)
    W=2**14+96
    u=log(4/3)
    tail=(1200+1/(1-exp(-u/2)))*exp(384*(exp(u)-1)-600*u)
    deletion=(2*W+4*(2*W)**2)/2**38+W**2/2**45+tail
    assert deletion < 1/32
    assert .75-3/16 > (1+1/1024)/2
    assert 4-3/16-1200/1024 > 2
    assert (2**38+1)+4806*(1200+1) < 2**40
    print('expected deletion fraction at most',round(deletion,7))


if __name__ == '__main__':
    margins()
    for n in range(2,5):
        edges = list(combinations(range(n),2))
        check(n,edges,n<4)
        check(n,[(i,(i+1)%n) for i in range(n)])
    check(4,[(0,1),(1,0),(2,1)])
    print(dict(out))
