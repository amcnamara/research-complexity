"""Finite structural checks with explicit toy term families, not HC instances."""
from itertools import combinations, product
from fractions import Fraction as F
from math import comb

def all_sets(universe):
    for n in range(len(universe)+1):
        for xs in combinations(universe,n):
            yield frozenset(xs)

def affine():
    # Enumerate all output maps in tiny dimensions. Check the exact moment law
    # without making any oracle calls or constructing a witness recognizer.
    count = 0
    for v in (2,3):
        X = range(2**v)
        for j in range(v+1):
            cells = []
            for rows in product(range(2**(v+1)),repeat=j):
                cell = frozenset(x for x in X if all(((x+2**v)&r).bit_count()%2==0
                                                    for r in rows))
                cells.append(cell)
            for s in all_sets(X):
                hist = [len(s & y) for y in cells]
                a = F(len(s),2**j)
                assert sum(hist) == a*len(cells)
                assert sum(y*y for y in hist) <= (a*a+a)*len(cells)
                prob = F(sum(int(y>0) for y in hist),len(cells))
                assert a<1 or prob>=F(1,2)
                assert a>F(1,8) or prob<=F(1,8)
                count += 1
    print('affine moment and threshold cases',count)

def history():
    universe = frozenset(range(7))
    classes = (
        [frozenset((i,(i+1)%7,(i+3)%7)) for i in universe],
        [frozenset(range(5)),frozenset([2,3,6]),frozenset([0,4,5,6])],
        [frozenset(x) for x in combinations(universe,4)]
    )
    paths = copies = failures = positive = 0
    for terms in classes:
        for Y in all_sets(universe):
            yes = [c for c in terms if c<=Y]
            for t in (2,3,4):
                P = B = frozenset()
                steps = []
                long = lambda: [c for c in terms if c.isdisjoint(B) and len(c-P)>=t]
                while (s := long()):
                    unread = universe-P-B
                    cnt = {i:sum(i in c for c in s) for i in unread}
                    # Adversarial distortion within the specified factors.
                    i = max(cnt,key=lambda i:(16 if i%2 else 1)*cnt[i])
                    assert i in unread and cnt[i]*16*len(universe)>=len(s)*t
                    steps.append((i,i in Y))
                    if i in Y:
                        P = P | {i}
                    else:
                        B = B | {i}
                        assert len(long())*16*len(universe)<=len(s)*(16*len(universe)-t)
                assert [(i in Y,i in B) for i,b in steps]==[(b,not b) for i,b in steps]
                U = universe-P-B
                assert all(len(c&U)<t for c in yes)
                paths += 1
                for m in (2,4):
                    for h in (0,1):
                        for E0 in combinations(universe,m):
                            E = frozenset(E0)
                            good = any(c<=P | ((Y&U)-E) | set(I)
                                       for n in range(h+1) for I in combinations(E&Y,n)
                                       for c in terms)
                            assert not good or yes
                            if yes:
                                positive += 1
                                R = yes[0]&U
                                assert good or len(R&E)>h
                                failures += not good
                            copies += 1
    print('toy paths, branches across sets, true rows, actual fallback rows',
          paths,copies,positive,failures)
    assert failures>0

def residual():
    cases = 0
    for n in range(4,33):
        for m in range(1,n+1):
            for t in range(1,n+1):
                for h in (0,1,2):
                    # Distribution of the intersection with t-1 residuals.
                    prob = sum(comb(t-1,j)*comb(n-t+1,m-j)
                               for j in range(h+1,min(m,t-1)+1))
                    assert F(prob,comb(n,m)) <= comb(t,h+1)*F(m,n)**(h+1)
                    cases += 1
    print('residual tail controls',cases)

if __name__=='__main__':
    affine()
    history()
    residual()
