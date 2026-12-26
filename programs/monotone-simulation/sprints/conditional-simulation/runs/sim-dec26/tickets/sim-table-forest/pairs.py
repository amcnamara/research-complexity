"""Exact role counts, oriented swaps and prefixes on labelled pairs."""
from collections import Counter, defaultdict
from itertools import product, combinations
from fractions import Fraction
from math import comb

def choices(s, k):
    return map(frozenset,combinations(s,k))

def subsets(s):
    for k in range(len(s)+1):
        yield from choices(s, k)

def probe(z):
    # Deterministic, without access to any unused orientation.
    available = list(range(len(z)))
    trace = []
    h = 2
    while available:
        i = available.pop(h % len(available))
        first = h % 2
        reply = z[i] ^ first
        trace.append((i,first,reply))
        h = 3*h+reply+1
    return trace

def histories():
    cnt = 0
    for n in range(1,10):
        records = defaultdict(Counter)
        for z in product((0,1),repeat=n):
            trace = probe(z)
            for j in range(n+1):
                exposed = {i for (i,_,_) in trace[:j]}
                remaining = [i for i in range(n) if i not in exposed]
                for I in [[], remaining[:1], remaining[-2:]]:
                    # Hold extra positions fixed by identity, separately from
                    # their values. Duplicate I choices repeat whole fibers.
                    actual = tuple(z[i] for i in remaining if i not in I)
                    record = (tuple(trace[:j]),tuple((i,z[i]) for i in I))
                    records[record][actual] += 1
        for row in records.values():
            assert len(row)==2**len(next(iter(row))) and len(set(row.values()))==1
            cnt += 1
    print("prefix and extra-pin fibers",cnt)

def roles():
    U = frozenset(range(8))
    E = frozenset(range(6))
    pairs = [frozenset((i,i+1)) for i in (0,2,4)]
    count = conditioned = swaps = projections = 0
    for A in choices(U,2):
        for C in choices(U-A,2):
            for R in choices(U-A-C,2):
                fibers = defaultdict(set)
                for X in subsets(A):
                    for Z in subsets(C):
                        Y = X|Z
                        active = [p for p in pairs
                                  if p&A and p&C and len(p&Y)==1]
                        fixed = Y-frozenset().union(*active)
                        orientations = tuple(bool(p&A&Y) for p in active)
                        fibers[tuple(active),fixed].add(orientations)
                        count += 1
                        if len(X)!=1 or len(Z)!=1:
                            continue
                        conditioned += 1
                        for D in choices(E&R,1):
                            W = Y|D
                            for pair in active:
                                if not pair&A&Y:
                                    continue
                                change = W ^ pair
                                assert len(change)==len(W)==len(Y)+1
                                assert len(change&A)==0 and len(Y&A)==1
                                assert all(len(p&W)==len(p&change) for p in pairs)
                                swaps += 1
                                for partial in (False,True):
                                    xp = W-D if partial else W
                                    xn = U-W
                                    yp = change-D if partial else change
                                    yn = U-change
                                    assert X<=xp and not X<=yp
                                    assert yp<=change and yn<=U-change
                                    assert all(len(p&xp)==len(p&yp) and
                                               len(p&xn)==len(p&yn) for p in pairs)
                                    projections += 1
                for (active,_),row in fibers.items():
                    assert len(row)==2**len(active)
    assert swaps>0 and count==4*conditioned
    print("role words, conditioned words, swaps and rail tests",
          count,conditioned,swaps,projections)

def orientation_count():
    tests = 0
    for n in range(1,7):
        # A or C each have probability 1/4 and their bit is fair.
        # The other four symbols stand for ignored or reserve states.
        pair_options = [(u,v) for u in range(8) for v in range(8)]
        opposite = sum({u//2,v//2}=={0,1} and u%2!=v%2 for u,v in pair_options)
        assert Fraction(opposite,64)==Fraction(1,4)**2
        assert sum(comb(n,k)*opposite**k*(64-opposite)**(n-k)
                   for k in range(n+1))==64**n
        tests += 1
    print("independent-role controls",tests)

if __name__=="__main__":
    histories()
    roles()
    orientation_count()
