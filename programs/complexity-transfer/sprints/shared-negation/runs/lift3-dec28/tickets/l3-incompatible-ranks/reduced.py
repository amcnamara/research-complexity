"""Small exact tests of repeated restrictions in the joint quotient."""
from itertools import product, combinations_with_replacement
from collections import Counter
out = Counter()
Z = frozenset([0])
S = frozenset([0,1])


def span(gens):
    space = {0}
    for g in gens:
        if g not in space:
            space |= {x ^ g for x in space}
    return frozenset(space)


def total(parts):
    return span(frozenset().union(*parts))


def stages(menu):
    D = [total(options) for options in menu]
    result = [D]
    while True:
        other = [total([S]+D[:i]+D[i+1:]) for i in range(len(D))]
        new = [total([D[i] & C & other[i] for C in opts])
               for i,opts in enumerate(menu)]
        if new == D:
            return result
        D = new
        result.append(D)


def exact(lists,t):
    return {t ^ a ^ b for a,b in product(*lists) if t ^ a ^ b in S}


def recover(series,lists,t):
    # Returns None on guard failure. Signs of all references are
    # recovered by testing the one-hot class, not a preferred point.
    for step,D in enumerate(series):
        ref = []
        for L,R in zip(lists,D):
            classes = {min(x^a for a in R) for x in L}
            if len(classes)!=1:
                return None
            ref.append(next(iter(classes)))
        residual = t ^ ref[0] ^ ref[1]
        if step+1 < len(series):
            lists = [{x for x in L if residual ^ ref[i] ^ x in total([S,D[1-i]])}
                     for i,L in enumerate(lists)]
    predicted = {v for v in S if residual ^ v in total(D)}
    if len(predicted)==1:
        return predicted
    return None


def test():
    # shared coordinate 4; separate ambiguous coordinates 2,8
    # with alternative lifts through switch 1
    menu = [[span((4,2)),span((4,3))],[span((4,8)),span((4,9))]]
    series=stages(menu)
    assert len(series)==2 and total(series[-1])==span([4])
    assert 1 in total(series[0])
    for a,b in product(*menu):
        assert 1 not in total([a,b])
        for r,s,t in product(range(16),repeat=3):
            lists = ({x^r for x in a},{x^s for x in b})
            answer = exact(lists,t)
            got = recover(series,lists,t)
            assert got==answer and len(got)==1
            out["translated cases"] += 1
    # Include malformed local lists. A returned bit must be forced
    # for every true witness. Existence need not be certified.
    for d,e,t in product(range(1,16),range(1,16),range(16)):
        lists=({2*j for j in range(4) if d>>j&1},
               {4*j for j in range(4) if e>>j&1})
        hit=exact(lists,t)
        got=recover(series,lists,t)
        if got is not None:
            assert hit<=got
            out["safe predictions"]+=1
            if not hit:
                out["not existence"]+=1
        else:
            out["fallbacks"]+=1
    assert out["not existence"]


def stairs():
    for n in range(1,10):
        menu = [[span([2]),span([3])]]
        for j in range(1,n):
            menu.append([span([2<<j]),span([(2<<j) ^ (1<<j)])])
        seq=stages(menu)
        assert len(seq)==n+1 and total(seq[-1])==Z
        assert all(1 in total(D) for D in seq[:-1])
        for chosen in product(*menu):
            assert 1 not in total(chosen)
            out["triangular choices"] += 1


def stall():
    # Each block offers one line. Search for a safe pair allowing
    # both directions in the aggregate but stuck under the tests.
    options=list(combinations_with_replacement(range(2,8),2))
    for a,b in product(options,repeat=2):
        menu=[[span([x]) for x in pair] for pair in (a,b)]
        if any(1 in total(c) for c in product(*menu)):
            continue
        out["independent pairs"] += 1
        if 1 in total(stages(menu)[-1]):
            out["stuck pairs"] += 1
    assert out["stuck pairs"]


if __name__ == "__main__":
    test()
    stairs()
    stall()
    print(dict(out))
