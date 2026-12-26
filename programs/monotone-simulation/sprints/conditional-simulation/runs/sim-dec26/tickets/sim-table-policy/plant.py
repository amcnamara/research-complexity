"""Exact likelihood and forest-gadget controls for the positive conversion."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb,prod
from random import Random

def sets(n,k):
    return [frozenset(s) for s in combinations(range(n),k)]

def blocks():
    words = draws = zero = 0
    for b in range(2,9):
        all_edges = frozenset(range(b))
        for x in (0,1):
            k = b//2+x
            p = F(k if x else b-k,b)
            assert p>=F(1,2)
            for size in range(1,b+1):
                for E in sets(b,size):
                    hist = Counter()
                    for e in E:
                        for fixed in combinations(all_edges-{e},b//2):
                            y = frozenset(fixed) | ({e} if x else set())
                            assert (len(y)>b//2) == bool(x)
                            hist[y,e] += 1
                            draws += 1
                    den = sum(hist.values())
                    for y in sets(b,k):
                        S = y if x else all_edges-y
                        cnt = sum(hist[y,i] for i in E)
                        assert F(cnt*comb(b,k),den)==len(E&S)/(p*size)
                        zero += not cnt
                        for i in E&S:
                            assert F(hist[y,i],cnt)==F(1,len(E&S))
                        words+=1
    print('single-group draws, density cases, null fibers',draws,words,zero)

def choose_after():
    cases = 0
    E = sets(6,5)
    U = frozenset(range(6))
    for x in product((0,1), repeat=2):
        words = [sets(6,3+t) for t in x]
        total = F()
        seen = set()
        for y in product(*words):
            match = [w if t else U-w for t,w in zip(x,y)]
            ratios = [[F(len(w&e)*6,5*len(w)) for w in match] for e in E]
            # Worst likelihood chosen after both groups are visible.
            i = min(range(len(E)),key=lambda i:prod(ratios[i]))
            seen.add(i)
            assert min(ratios[i])>=F(3,4) and prod(ratios[i])>=F(1,2)
            # One adversarial request per live-zero group when possible.
            ok = prod(1-F(1,len(w&E[i])) for w,t in zip(match,x) if not t)
            hit = sum(F(1,len(w&E[i])) for w,t in zip(match,x) if not t)
            assert 1-ok<=hit
            total += prod(ratios[i]) * ok
            cases += 1
        assert len(seen)>1
        assert total/prod(map(len,words))>=F(1,8)
    print('adaptive two-group density cases',cases)

def select():
    rng=Random(92)
    passed = 0
    for n in (16,24,40):
        F0 = set(combinations(range(n),2))
        for _ in range(8):
            centers = {i for i in range(n) if rng.randrange(2)}
            if not centers or len(centers)==n:
                continue
            forest = [tuple(sorted((i,rng.choice(sorted(centers)))))
                      for i in range(n) if i not in centers]
            # On subwords, a value-one record is selectable at a leaf
            # exactly when the data edge to its own singleton is high.
            assert set(forest) <= F0
            assert len({v for e in forest for v in e if v not in centers})==len(forest)
            for data in product((0,1),repeat=6):
                if len(forest)<6:
                    continue
                allowed = {e for e,h in zip(forest,data) if h}
                bits = [sum(data[:3])>=2,sum(data[3:5])>=2]
                possible = any(set(e for e,h in zip(forest,y) if h)<=allowed
                               for y in product((0,1),repeat=5)
                               if sum(y[:3])>=2 and sum(y[3:5])>=2)
                assert possible == all(bits) # the last edge is reserve
                passed+=1
    print('forest records, including an ignored reserve bit',passed)

def budgets():
    checked = 0
    for r in range(1,10):
        for a in range(r+1):
            g = r+1
            for x in range(r+1):
                for deleted in range(x+1):
                    weight = x-deleted
                    count = a+g-weight
                    assert 0<=count<=a+g and weight+count-a == g
                    checked+=1
    print('reserve completions after masking',checked)

if __name__=='__main__':
    blocks()
    choose_after()
    select()
    budgets()
