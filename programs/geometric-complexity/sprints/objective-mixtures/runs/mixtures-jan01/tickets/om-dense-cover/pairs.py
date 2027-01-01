"""Exact checks of the signed-copy and four-edge estimates in pairs.md."""
from fractions import Fraction as F
from itertools import combinations, product


def pairings(items):
    if items:
        i = items[0]
        for j in items[1:]:
            for tail in pairings(tuple(x for x in items[1:] if x != j)):
                yield ((i,j),) + tail
    else:
        yield ()


def signed(n):
    # Three one-dimensional spaces and three rank-two spaces.
    basis = [(1,)*n, (1,1)+(0,)*(n-2), (1,0)*(n//2)]
    planes = [tuple((int(i == 0),int(i == 1)) for i in range(n)),
              tuple((1,(-1)**i) for i in range(n)),
              tuple((1,i) for i in range(n))]
    hits = [0]*6
    terms = 0
    for pairs in pairings(tuple(range(n))):
        for signs in product((-1,1), repeat=len(pairs)):
            rows = [(i,j,s) for (i,j),s in zip(pairs,signs)]
            for k,v in enumerate(basis):
                hits[k] += all(v[i] == s*v[j] for i,j,s in rows)
            for k,v in enumerate(planes,3):
                eq = [(v[i][0]-s*v[j][0],v[i][1]-s*v[j][1]) for i,j,s in rows]
                hits[k] += all(a*d == b*c for (a,b),(c,d) in combinations(eq,2))
            terms += 1
    assert hits[0]*2**(n//2) == terms
    assert hits[1]*2*(n-1) == terms
    assert hits[3]*(n-1) == terms
    return terms, [F(h,terms) for h in hits]


def recurrence():
    # The real recurrence bound remains informative beyond enumeration.
    last = [F(0)]+[F(1)]*16
    count = 0
    rows = {}
    for n in range(2, 258, 2):
        last = [F(0)]+[min(F(1),F(r,n-1)+(last[r]+last[r-1])/2)
                       for r in range(1,17)]
        rows[n] = last
        for r,value in enumerate(last):
            assert n*value <= 8*r*r
            count += 1
    return count, rows


def rectangles(n):
    edges = list(combinations(range(n),2))
    sets = [{e for e in edges if e[0] in c or e[1] in c}
            for c in ({0},{1,3},{2,4,6})]
    sets += [{e for e in edges if sum(e) % 4 == k} for k in range(4)]
    count = covered = 0
    for pairing in pairings(tuple(range(n))):
        seen = set()
        for u,v in combinations(pairing,2):
            block = {tuple(sorted(e)) for e in product(u,v)}
            assert len(block) == 4 and not block & seen
            seen.update(block)
            covered += any(block <= I for I in sets)
        assert seen == set(edges)-set(pairing)
        count += 1
    assert covered*(n-1)*(n-3) <= count*sum(len(I)**2 for I in sets)
    return count, covered


if __name__ == "__main__":
    tested, table = recurrence()
    print("recurrence entries:", tested)
    for n in (4,6,8,10):
        count, fractions = signed(n)
        assert all(x <= table[n][1 if k < 3 else 2] for k,x in enumerate(fractions))
        print("labels, signed tests, hits:", n, count, *fractions)
    for n in (8,10,12):
        print("labels, matchings, rectangles:", n,*rectangles(n))
