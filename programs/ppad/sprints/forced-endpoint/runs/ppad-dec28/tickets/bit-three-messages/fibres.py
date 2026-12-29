"""Small finite tests for the proof in lower.md. Letters use low guard bits."""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import prod

from product import permute


def select(x, mask):
    return tuple(v for i,v in enumerate(x) if mask >> i & 1)


@cache
def prune(words):
    if not words or not words[0]:
        return words
    by_first = defaultdict(list)
    for word in words:
        by_first[word[0]].append(word[1:])
    live = {k: t for k, w in by_first.items() if (t := prune(tuple(w)))}
    if len(live) <= 2:
        return ()
    return tuple((x,)+u for x in sorted(live) for u in live[x])


def projection_check():
    # All possible first classes on two letters, each one datum and one guard bit.
    universe = tuple(product(range(4), repeat=2))
    probes = 0
    different = 0
    for code in range(1, 1 << len(universe)):
        C = [x for i,x in enumerate(universe) if code >> i & 1]
        scores = []
        for mask in range(4):
            projected = tuple(sorted({select(x, mask) for x in C}))
            tree = prune(projected)
            depth = mask.bit_count()
            scores.append(2**(2-depth)*len(tree))
            if depth and tree:
                guards = defaultdict(list)
                for leaf in tree:
                    guards[tuple(x & 1 for x in leaf)].append(leaf)
                marker = max(guards, key=lambda r: len(guards[r]))
                fibres = guards[marker]
                assert (1 << depth)*len(fibres) >= len(tree)
                for v in fibres:
                    for k in range(depth+1):
                        assert any(z[:k] == v[:k] and all((z[j] & 1) != marker[j]
                                   for j in range(k,depth)) for z in tree)
                        probes += 1
                        different += k < depth
        assert sum(scores) >= len(C)
        assert 4*max(scores) >= len(C)
    return len(range(1, 1 << len(universe))), probes, different


def column_check():
    # All possible surviving sets on four data coordinates.
    s = 4
    perms = list(permutations(range(s)))
    tests = 0
    collisions = 0
    for code in range(1, 1 << (1 << s)):
        V = [i for i in range(1 << s) if code >> i & 1]
        columns = [tuple(v >> i & 1 for v in V) for i in range(s)]
        u = len(set(columns))
        assert len(V) <= 2**u
        signatures = defaultdict(int)
        for pi in perms:
            signatures[tuple(columns[i] for i in pi)] += 1
        assert max(signatures.values()) <= s**(s-u)
        tests += 1
        collisions += sum(k*(k-1)//2 for k in signatures.values())
    return tests, collisions


def cross_test():
    # A common real prefix and guards. Test differing vector images and
    # allow the competing predecessor to choose any split datum.
    cases = 0
    for s in (2,3,4):
        data = range(1 << s)
        for a,b in combinations(permutations(range(s)), 2):
            common = [d for d in data if permute(d,a) == permute(d,b)]
            for d in data:
                e = permute(d,a)
                if e == permute(d,b):
                    continue
                assert all((d,e) != (h,permute(h,b)) for h in data)
                for prefix in common:
                    head = (prefix,permute(prefix,a),1)
                    assert head == (prefix,permute(prefix,b),1)
                    X = [head,(d,e,1),(0,0,1)]
                    for y in data:
                        if y == d:
                            continue
                        Y = [head,(y,permute(y,a),1),(0,0,0)]
                        Z = [head,(d,permute(d,b),1),(0,0,0)]
                        for pi,other,out in ((a,Y,1),(b,Z,0)):
                            edges = [1]
                            for x,z in zip(X,other):
                                edges += [x[-1] == z[-1] and x[1] == permute(x[0],pi),
                                          x == z]
                            assert edges == [1,1,1,out,0,0,0]
                        cases += 1
    return cases


def tag_check():
    # All equality patterns on small orders. Only a single boundary is required.
    cases = 0
    for p in range(1,10):
        h = next(i for i in range(1,p+1) if i*i >= p)
        for sub in range(1 << p):
            order = sorted(range(p),key=lambda j: -(sub >> j & 1))
            for t in range(p+1):
                left = 0
                for z in list(range(h,p+1,h))+[p+1]:
                    if z > t:
                        break
                    left = z
                window = order[left:z-1]
                assert len(window) <= h
                assert left+sum(order.index(i)<t for i in window) == t
                cases += 1
    return cases


if __name__ == "__main__":
    assert prod((14, 4, 20)) == 1120
    a, b = Fraction(1,20), Fraction(1,6)
    assert a + 3*b + a/(b-a) == Fraction(137,140) < 1
    print("classes, tests of tails, nonempty tails", projection_check())
    print("data sets, indistinguishable pairs", column_check())
    print("co-promised disagreements", cross_test())
    print("orders and boundaries", tag_check())
