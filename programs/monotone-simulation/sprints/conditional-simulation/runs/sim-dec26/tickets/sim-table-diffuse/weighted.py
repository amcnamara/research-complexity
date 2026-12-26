"""Checks for the placement with weighted reserves. No graph oracle."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, prod
from random import Random

def layout():
    counts = 0
    for v in [*range(2048, 20001), *(2**i+j for i in range(15,64) for j in (-1,0,1))]:
        k,n,d = (v+1)//2,comb(v,2),v//4
        # Pair probabilities for incident and disjoint edges.
        internal = F(comb(v-d,2),n)
        cross = min(F(d,v-2),F(2*d*(v-d-2),(v-2)*(v-3)))
        assert internal >= F(1,2) and cross >= F(1,5)
        p = e = v//64  # Separate worst cases.
        z = v-k-e
        assert k+e <= v-d and F(k-p-2,v) >= F(12,25)
        assert comb(k+e,2) <= F(n,3)
        assert comb(k-p,2)+F(15,16)*z*(k-2) >= F(2*n,3)
        assert 1+v//256 <= v//128 and F(v//256,v)>=F(1,512)
        counts += 1
    print('orders, split and shift inequalities', counts)

def split():
    v = 12
    edges = list(combinations(range(v),2))
    rng = Random(803)
    cnt = 0
    for weights in [[1 for _ in edges],[int(not x) for x,y in edges],
                    [int(x%2==0 and y==x+1) for x,y in edges],
                    *[[rng.randrange(100) for _ in edges] for _ in range(7)]]:
        den = sum(weights)
        assert max(weights)*6 <= den
        acc = []
        for d in combinations(range(v),v//4):
            w = sum(a for (x,y),a in zip(edges,weights) if x not in d and y not in d)
            c = sum(a for (x,y),a in zip(edges,weights) if (x in d) != (y in d))
            acc.append(w*c)
            cnt += 1
        assert F(sum(acc),den*den*len(acc)) >= F(1,12)
    print('small weighted splits',cnt)

def draws():
    cases = orders = 0
    for weights in [(1,1,2,2,3,3,4),(0,2,3,3,5,5,6),(1,)*7]:
        for length in (1,2,3):
            room = sum(weights)-length*max(weights)
            if room <= 0:
                continue
            draws = []
            for path in permutations(range(7),length):
                denom = sum(weights)
                p = F(1)
                for i in path:
                    p *= F(weights[i],denom)
                    denom -= weights[i]
                draws.append((path,p))
                orders += 1
            assert sum(p for _,p in draws) == 1
            for n in range(8):
                for t in combinations(range(7),n):
                    price = sum(weights[i] for i in t)
                    if price > room:
                        continue
                    actual = sum(p for path,p in draws if set(t).isdisjoint(path))
                    assert actual >= (1-F(price,room))**length
                    cases += 1
    print('ordered reserve paths and avoidance cases',orders,cases)

def exposures():
    # Expose some addresses. Select requests adaptively from those revealed.
    # Verify (14) and a paid conflict mask over each remaining product law.
    rng = Random(123)
    cnt = rows = 0
    for masses in (((1,2,3),(2,0,5),(4,3,2),(1,3,4)),
                   ((0,1,5),(1,6,0),(3,2,4),(1,2,4))):
        B = min(map(sum,masses))
        for word in product((0,1),repeat=4):
            high = [j for j,t in enumerate(word) if t]
            hidden = [j for j,t in enumerate(word) if not t]
            for visible in product(range(3),repeat=len(high)):
                if any(not masses[j][i] for j,i in zip(high,visible)):
                    continue
                for cost in (1,3,4,9):
                    t = {(j,rng.randrange(3)) for j in hidden}
                    while sum(masses[j][i] for j,i in t) > cost:
                        t.remove(max(t,key=lambda x:(masses[x[0]][x[1]],x)))
                    expected = survives = F(0)
                    for choice in product(range(3),repeat=len(hidden)):
                        path = dict(zip(hidden,choice))
                        p = prod(F(masses[j][i],sum(masses[j])) for j,i in path.items())
                        mask = {j for j,i in path.items() if (j,i) in t}
                        assert not set(high)&mask
                        expected += p*len(mask)
                        if len(mask) <= 2*cost//B:
                            survives += p
                        rows += 1
                    assert expected == sum(F(masses[j][i],sum(masses[j])) for j,i in t)
                    assert expected <= F(cost,B) and survives >= F(1,2)
                    cnt += 1
    print('exposed cases and weighted hidden draws',cnt,rows)

if __name__ == '__main__':
    layout()
    split()
    draws()
    exposures()
