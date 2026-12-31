"""Verify prescribed exchange prices, not a search for contacts or objectives."""
from itertools import product, combinations
from math import gcd
from coincidence import edges, middle


def gaps():
    n = 0
    for u,v,p,q in product(range(-5,6),repeat=4):
        assert (max(u+p,v+q)==max(u+q,v+p)) == (u==v or p==q)
        n += 1
    plus = lambda a,b: {x+y for x in a for y in b}
    u,v,p,q = {0,2,6},{1,3,7},{0},{3,5,9,129}
    assert {x%2 for x in plus(u,p)|plus(v,q)} == {0}
    assert {x%2 for x in plus(u,q)|plus(v,p)} == {1}
    print(n, 'crossed-gap checks and two parity sets')


def charts():
    prices = sides = 0
    for d in range(10,14):
        words = tuple(frozenset(range(k,d,2)) for k in (0,1))
        for i,e in product(range(d),range(2)):
            b,opposite = sorted(words,key=lambda z:(i in z)!=bool(e))
            free = [t for t in range(d) if t!=i]
            j = next(t for t in free if t in b and t>=6)
            k = next(t for t in free if t not in b and t>=6)
            x = (b - {j}) | {k}
            assert (i in x) == bool(e)
            pair = tuple(sorted((j,k)))
            free_edges = list(q for q in edges if i not in q)
            p = free_edges[0]
            assert not set(p)<=x and not set(p)<=b
            # Each center class, with the canonical all-zero star included.
            stars = [[0]*d] + [[v]*d for v in (-1,1)] + [
                [(t+h)%3-1 for t in range(d)] for h in (0,1,2)]
            for u in stars:
                u[i] = 0
                t = 1+sum(max(-a,0) for a in u) if e else -1-sum(max(a,0) for a in u)
                star = tuple(sum(u[h] for h in q) if i in q else 0 for q in edges)
                assert middle(star)==0
                def primary(z):
                    return int(i in z)*t+(int(i in z)-e)*sum(u[h] for h in z)
                assert primary(x)==primary(b)==e*t>primary(opposite)
                for L in (1,2,10,50):
                    K=2**L+1
                    y={(h,):10*K*(1 if h in b else -1) for h in free}
                    y[j,],y[k,],y[pair]=2*K,2*K+2,-4*K
                    y[p]=K
                    y[free_edges[1]]= -K if max(star)>0 else 2*K
                    if len(free_edges)==3:
                        y[free_edges[2]]=-K
                    # Other singles force every frozen bit independently.
                    assert sum(abs(y.get(q,0)) for q in edges)<10*K
                    def val(z):
                        return sum(v for q,v in y.items() if set(q)<=z)
                    scale = 1+2*sum(map(abs,y.values()))
                    assert scale*primary(b)+val(b)>scale*primary(opposite)+val(opposite)
                    W = middle(tuple(scale*r+y.get(q,0) for r,q in zip(star,edges)))
                    assert W==K and K*(val(x)-val(b))==2*W
                    norm = {q:K*(int(set(q)<=x)-int(set(q)<=b))-2*(q==p)
                            for q in [(h,) for h in free]+list(combinations(free,2))}
                    assert (norm[j,],norm[k,],norm[p])==(-K,K,-2)
                    assert gcd(*norm.values())==1 and sum(norm[q]*y.get(q,0) for q in norm)==0
                    prices += 1
                    for change in (-1,0,1):
                        y[k,] += change
                        # Verify the prescribed winner against just the other three local states.
                        for bits in (set(),{j},{j,k}):
                            assert val(x)>val((x-{k})|bits)
                        assert K*(val(x)-val(b))-2*W==change*K
                        y[k,] -= change
                        sides += 1
    print(prices,'projected bend prices and',sides,'two-bit local checks')


if __name__=='__main__':
    gaps()
    charts()
