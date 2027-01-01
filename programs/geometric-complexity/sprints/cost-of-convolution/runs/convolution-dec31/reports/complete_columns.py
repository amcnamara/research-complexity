"""Finite arithmetic fixtures for the published two-part slack comparison.
Only three subset coordinates and four positions. No optimization or lift search.
"""
from itertools import combinations, permutations, product

PAIRS = ((0, 1), (0, 2), (1, 2))
K, L = 28, 10
UP = (1, 1, 1, 0, 0, 0, 1, 1, 1)


def coefficients(b):
    return b + tuple(-v for v in b) + tuple(b[i]*b[j] for i, j in PAIRS)


def discrepancy(p):
    for i, (a, b) in enumerate(zip(p, UP, strict=True)):
        if a not in (b-1, b):
            return (i,)
    for i in range(3):
        if p[i]+p[i+3]:
            return (i, i+3)
    for t, (i, j) in enumerate(PAIRS):
        if p[6+t] != p[i]*p[j]:
            return (i, j, 6+t)
    return ()


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def test():
    # Include all masks, even those outside the fixed cardinality slice.
    choices = [coefficients(b) for b in product((0,1), repeat=3)]
    samples = set(product(*[(b-1, b) for b in UP]))
    for c in choices:
        for i, b in enumerate(UP):
            for v in (b-2,b-3):
                samples.add(c[:i]+(v,)+c[i+1:])
    seen, negative, count, tight = set(), 0, 0, 0
    for u, w, a, b, d in product((0,1), repeat=5):
        bits = (a,b,d)
        read = tuple(u*x for x in bits)+tuple(w*x for x in bits)+(a*b,a*d,b*d)
        base = w-u*w
        for c in choices:
            t = u+1-w+dot(c[:3],bits)
            h = base+dot(c,read)
            assert 2*h == (t-1)*(t-2) and h >= 0
            assert L+h == (L-sum(read))+base+dot(tuple(v+1 for v in c),read)
            for p in samples:
                bad = discrepancy(p)
                seen.add(len(bad))
                delta = tuple(x-y for x,y in zip(c,p,strict=True))
                penalties = tuple(K*x*x+x*y for x,y in zip(delta,read,strict=True))
                provisional = base+dot(p,read)
                assert provisional >= -27 and min(penalties) >= 0
                if provisional < 0:
                    assert bad and any(delta[i] for i in bad)
                    assert provisional+sum(penalties[i] for i in bad) >= 0
                    negative += 1
                target = h + K*dot(delta,delta)
                assert provisional + sum(penalties) == target
                count += 1
                tight += int(target == 0)
    assert seen == {0,1,2,3} and negative and tight
    print('mask cells, negative provisional values, exact ties', count, negative, tight)
    print('index tuples, possible failure sizes including none',len(samples),sorted(seen))


def prefix():
    counts = ties = 0
    for positions in permutations(range(1,5)):
        for r in range(5):
            for subset in combinations(range(4),r):
                twice = sum(2*positions[i]-1 for i in subset)-r*r
                slack = sum(positions[i] for i in subset)-r*(r+1)//2
                assert twice == 2*slack and slack >= 0
                assert (slack == 0) == (set(positions[i] for i in subset) == set(range(1,r+1)))
                counts += 1
                ties += int(slack==0)
    print('prefix cells and ties',counts,ties)


if __name__ == '__main__':
    test()
    prefix()
