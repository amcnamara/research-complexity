"""Exact local tie fixtures. No graph search or objective oracle."""
from itertools import permutations, combinations, product
from math import factorial
from collections import Counter


def fibers():
    tests = 0
    for n in range(2, 7):
        # Canonical strings for all partitions of the n labels.
        perms = list(permutations(range(n)))
        for rest in product(range(n), repeat=n-1):
            a = (0,)+rest
            if any(x > max(a[:j])+1 for j,x in enumerate(a) if j):
                continue
            counts = Counter(tuple(a[i] for i in p) for p in perms)
            c = len(set(a))
            assert max(counts.values()) <= factorial(n-c+1)
            for z in counts:
                assert len(set(z)) == c
            tests += len(counts)
    print("permutation class tests", tests)


def fixture():
    # Two selector bits, two genuine blocks, one spare label per round.
    b, t, L = 2, 2, 1
    m = b + (b+1)*L
    D = L+1
    H = m*m+2
    M = 4*(m+2)
    tests = ties = clearance = faces = 0
    # All exposures below have been multiplied by D*H.
    for perms in product(permutations(range(b+1)), repeat=t):
        labels = [(1,2)+p for p in perms]

        def fee(z):
            return D*(2*m+2) if not z else (2*z-1)*D*D-int(z==1)

        mixed = [[-fee(z) for z in row] for row in labels]
        words = set()
        for sel in range(1 << t):
            u = sel.bit_count()
            for pay in range(1 << m):
                v = pay.bit_count()
                slack = D*H*(u-1)**2 + D*(u-v*v)
                for i in range(t):
                    if sel >> i & 1:
                        slack -= sum(mixed[i][j] for j in range(m) if pay >> j & 1)
                assert slack >= 0
                if not slack:
                    words.add((sel,pay))
                tests += 1
        prescribed = set()
        for i in range(t):
            for a in range(1,b+1):
                w = [M*(2*a*D*D+p) for p in mixed[i]]
                mask = tuple(0 < z for z in w)
                assert mask == tuple(0 < q <= a for q in labels[i])
                prescribed.add((1<<i, sum(1<<j for j in range(m) if mask[j])))
                score = D*(H-1)
                for j in range(m):
                    for v in (D, mixed[i][j]):
                        assert abs(w[j]) > abs(v)
                        read = max(w[j]+v,0)-max(w[j],0)
                        assert read == v*int(mask[j])
                        score += read
                        clearance += 1
                for j,k in combinations(range(m),2):
                    z = min(w[j],w[k])
                    assert abs(z) > 2*D
                    read = max(z+2*D,0)-max(z,0)
                    assert read == 2*D*int(mask[j] and mask[k])
                    score += read
                    clearance += 1
                assert score == D*H
                ties += 1
        assert words == prescribed and len(words) == t*b
        faces += 1
    print("centers", faces, "word slacks", tests, "ties", ties, "mask clearances", clearance)


def cut():
    # Two independent rows with one shared cut port. Replacing the
    # port can change either row, but their fixed combination survives.
    cases = 0
    for a,b,c,d in product(range(-2,3),repeat=4):
        for p,q in product(range(-1,2), repeat=2):
            if p == q == 0:
                continue
            seen = set()
            for x,y in product(range(-2,3),repeat=2):
                r,s,t,u = a+p*x,b+p*y,c+q*x,d+q*y
                if r*u != s*t:
                    v = (q*r-p*t, q*s-p*u)
                    assert v != (0,0)
                    seen.add(v)
                    cases += 1
            assert len(seen) <= 1
    print("independent two-row substitutions", cases)


def flags():
    # 0,1 are strict. Tied gate 2 selects either directly or through
    # tied gate 3. The observed strict predecessors depend on both ties.
    masks = [(0,0,1,1,0),(0,0,1,1,1)]
    strings = list(product((0,1),repeat=5))
    def mix(mask,a,b):
        return tuple(x if m else y for m,x,y in zip(mask,a,b))
    for mask in masks:
        total = 0
        for x in strings:
            req = {0} if x[2] else ({1} if x[3] else {0,1})
            count = 0
            for y in strings:
                z,aux = mix(mask,x,y),mix(mask,y,x)
                assert mix(mask,z,aux)==x and mix(mask,aux,z)==y
                if all(z[i] == i for i in req):
                    count += 1
            assert count * 2**len(req) == len(strings)
            total += count
        print("successful completions", total, "of", len(strings)**2)


if __name__ == "__main__":
    fibers()
    fixture()
    cut()
    flags()
