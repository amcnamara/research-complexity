"""Small exact controls for the counting and transcript arguments."""
from collections import Counter
from itertools import permutations, product
from math import factorial

from prints import permute, bit


def extensions(n):
    a = (1 << (n//2))-1
    b = sum(1 << i for i in range(0,n,2))
    group = [pi for pi in permutations(range(n)) if permute(a,pi) == b]
    assert len(group) == factorial(n//2)**2
    def children(prefix):
        return [x for x in range(1 << n)
                if x.bit_count() == n//2 and (x & prefix).bit_count() == n//4]
    X,Y = children(a),children(b)
    assert len(X) == len(Y)
    support = [0]*len(group)
    for i,x in enumerate(X):
        counts = Counter()
        for pos,pi in enumerate(group):
            y = permute(x,pi)
            counts[y] += 1
            support[pos] |= 1 << (i*len(Y)+Y.index(y))
        assert set(counts) == set(Y) and set(counts.values()) == {len(group)//len(Y)}
    checked = 0
    if n == 4:
        # Arbitrary first-message subsets of the balanced pair choices.
        for mask in range(1,1 << (len(X)*len(Y))):
            sizes = [(mask & hits).bit_count() for hits in support]
            assert sum(sizes)*len(Y) == mask.bit_count()*len(group)
            for t in range(1,len(X)+1):
                good = sum(c >= t for c in sizes)
                assert mask.bit_count()*len(group) <= len(Y)*(t*len(group)+len(X)*good)
                checked += 1
    return len(group),len(X)*len(Y),len(group)//len(Y),checked


def trim():
    words = list(product(range(2),repeat=2))
    pairs = list(product(words,repeat=2))
    mates = {}
    for l,(x,r) in enumerate(pairs):
        for i in range(3):
            mates[l,i] = sum(1 << j for j,(y,g) in enumerate(pairs)
                             if x == y and r[:i] == g[:i]
                             and all(a != b for a,b in zip(r[i:],g[i:])))
    kept = changed = 0
    for mask in range(1,1 << len(pairs)):
        beta = mask.bit_count() & 1
        def third(x,r):
            return x[0] ^ r[beta]
        classes = Counter()
        for l,(x,r) in enumerate(pairs):
            if not mask >> l & 1 or not all(mask & mates[l,i] for i in range(3)):
                continue
            kept += 1
            classes[r,third(x,r)] += 1
            for i in range(3):
                witnesses = mask & mates[l,i]
                j = (witnesses & -witnesses).bit_length()-1
                y,g = pairs[j]
                assert y == x and g[:i] == r[:i] and all(g[t] != r[t] for t in range(i,2))
                changed += third(y,g) != third(x,r)
        assert sum(classes.values()) <= 8*max(classes.values(),default=0)
    return (1 << len(pairs))-1,kept,changed


def records():
    n = 4
    perms = list(permutations(range(n)))
    rows = list(range(1,1 << n))
    def colour(d,pi):
        # Identity is the reference. First target is zero with equal guard.
        # The second comparison has a different guard on the actual pair.
        flags = [1,1,permute(d,pi) == d,d == 0,False,False,0]
        switches = [j for j in range(1,len(flags)) if flags[j-1] != flags[j]]
        assert len(switches) == 1
        return switches[0]%2
    agrees = []
    for pi in perms:
        allow = 0
        for i,d in enumerate(rows):
            assert colour(d,perms[0]) == 1
            assert colour(d,pi) == (d == permute(d,pi))
            allow |= colour(d,pi) << i
        agrees.append(allow)
    cases = separated = 0
    for mask in range(1,1 << len(rows)):
        V = [d for j,d in enumerate(rows) if mask >> j & 1]
        groups = Counter(tuple(bit(d,i) for d in V) for i in range(n))
        u = len(groups)
        surviving = sum(mask & ~allowed == 0 for allowed in agrees)
        exact = 1
        for size in groups.values():
            exact *= factorial(size)
        assert len(V) <= 2**u and surviving == exact <= n**(n-u)
        cases += 1
        separated += len(perms)-surviving
    return cases,separated


if __name__ == "__main__":
    for n in (4,8):
        print("prefix permutations, pairs, multiplicity, subset tests",extensions(n))
    print("reply classes, retained pairs, mates changing message three",trim())
    print("row sets, excluded permutations",records())
