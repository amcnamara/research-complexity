"""Finite checks of the one-step cover, history bound and cheap selected test."""
from itertools import combinations
from math import comb, factorial

def cap(n, K):
    return sum(comb(n,j) for j in range(n+1) if 3**j <= K*2**j)

def supports(n):
    return {b:sum(1 << x for x in range(1<<n)
                  if (b&x).bit_count()!=1) for b in range(1<<n)}

def one_step():
    # All menus of two arbitrary payload sets on three bits, including empty sets.
    n = 3
    columns = supports(n)
    count = 0
    peak = 0
    for a,b in combinations(range(1<<(1<<n)),2):
        unions = {0,a,b,a|b}
        good = [s for s,pattern in columns.items() if pattern in unions]
        shattered = [t for t in range(1<<n)
                     if len({s&t for s in good})==2**t.bit_count()]
        assert len(good) <= len(shattered) <= cap(n,2)
        assert all(3**u.bit_count() <= 2*2**u.bit_count() for u in shattered)
        count += 1
        peak = max(peak, len(good))
    print("one-step families and peak",count,peak)

def partitions(rest, b):
    if not rest:
        yield ()
    else:
        for block in combinations(rest,b):
            a=sum(1<<i for i in block)
            for tail in partitions([i for i in rest if i not in block],b):
                yield (a,)+tail

def history(n,b):
    h=n//b
    count = checks = 0
    raw = set()
    for blocks in partitions(list(range(n)),b):
        # The block head is the single carrying (1-|A intersect x|)^2.
        count += 1
        heads = [a & -a for a in blocks]
        raw.add(tuple(sorted(blocks)))
        for j,a in enumerate(blocks):
            old = sum(blocks[:j])
            mark = sum(heads[:j])
            for payload in range(1<<n):
                x = (payload & ~old) | mark
                coeff = [(1-(x&t).bit_count())**2 for t in blocks]
                assert not any(coeff[:j])
                assert (coeff[j]>0) == ((a&payload).bit_count()!=1)
                checks += 1
    assert count == factorial(n)//factorial(b)**h
    assert len(raw)*factorial(h) == count
    print("histories and leading tests",n,b,count,checks)

def deeper():
    n=6
    patterns=supports(n)
    count=0
    # A different pair of allowed sets at every prefix, chosen from available blocks.
    def follow(left,prefix):
        nonlocal count
        if not left:
            count+=1
            return
        blocks=[a for a in range(1<<n) if a.bit_count()==2 and a&left==a]
        seed = sum((j+1)*a for j,a in enumerate(prefix))
        u=patterns[blocks[seed%len(blocks)]]
        v=patterns[blocks[(seed+1)%len(blocks)]]
        good=[a for a in blocks if patterns[a] in (0,u,v,u|v)]
        assert len(good)<=cap(n,2)
        for a in good:
            follow(left^a,prefix+[a])
    follow(63,[])
    assert count<=cap(n,2)**3
    print("adaptive example",count)

def sizes():
    # Compare exact integers, including the threshold for a nontrivial bound.
    for r in (8,16,32,64):
        n=r*r
        demand=factorial(n)//factorial(r)**r
        limit=cap(n,n)**r
        classes=(demand+limit-1)//limit
        print("r, bit lengths of demand, capacity and forced classes",
              r,demand.bit_length(),limit.bit_length(),classes.bit_length())
        assert classes*limit>=demand>(classes-1)*limit
    assert classes>2**1000

if __name__=="__main__":
    one_step()
    history(4,2)
    history(6,2)
    history(6,3)
    deeper()
    sizes()
