"""Finite stress tests for the public elimination rule and its hypotheses."""
from fractions import Fraction
from itertools import combinations, product
from math import isqrt


def cuts(n, t):
    # Canonical ordered equal sides with the lexicographically first side first.
    nodes = range(n)
    for left in combinations(nodes, t):
        for right in combinations(sorted(set(nodes) - set(left)), t):
            if left < right:
                yield (sum(1 << i for i in left), sum(1 << i for i in right),
                       tuple(tuple(sorted((i, j))) for i, j in product(left, right)))


def candidates(tests, edges):
    return [(a, b) for a, b, cross in tests if all(e in edges for e in cross)]


def encode(n, pairs, true):
    allowed = (1 << n)-1
    bits = []
    for left, right in pairs:
        if (left | right) & ~allowed:
            continue
        assert not (left & true and right & true)
        bits.append(bool(left & true))
        allowed &= ~(right if bits[-1] else left)
    return bits, allowed


def decode(n, pairs, bits):
    allowed = (1 << n)-1
    it = iter(bits)
    for left, right in pairs:
        if (left | right) & ~allowed:
            continue
        allowed &= ~(right if next(it, False) else left)
    return allowed


def exact():
    count = words = 0
    for n, t in ((4, 1), (5, 2), (6, 2)):
        tests = list(cuts(n, t))
        edges = list(combinations(range(n), 2))
        for flags in product((0, 1), repeat=len(edges)):
            graph = {ij for ij, present in zip(edges, flags) if present}
            pairs = candidates(tests, graph)
            adjacency = [(1 << i) | (1 << j) for i, j in graph]
            count += 1
            for true in range(1 << n):
                if any(edge & true == edge for edge in adjacency):
                    continue
                bits, allowed = encode(n, pairs, true)
                assert true & ~allowed == 0 and len(bits)*t <= n
                assert decode(n, pairs, bits+[False]*(n//t-len(bits))) == allowed
                assert all((left | right) & ~allowed for left, right in pairs)
                words += 1
    print("common graph, graph and independent-set cases", count, words)


def perturbed():
    # The first and second tests have disjoint supports. The latter is strong.
    for t in (1, 2, 3):
        n = 4*t
        tests = list(cuts(n, t))
        groups = [list(range(k*t, (k+1)*t)) for k in range(4)]
        weak = set(product(groups[0], groups[1]))
        strong = set(product(groups[2], groups[3]))
        true = (1 << t) | (1 << (2*t))
        a = candidates(tests, weak | strong)
        b = candidates(tests, strong)
        bits, mask = encode(n, a, true)
        assert bits == [False, True] and mask & true == true
        assert decode(n, b, bits) & (1 << (2*t)) == 0
        for length in range(20, 43):
            gap = Fraction(1, 2**length)
            # H is one label vector. An alternate vector differs only on
            # the middle atom. G is halfway between the two vectors.
            masses = [(1+Fraction(1,5)-3*gap)/2, 2*gap, (1-Fraction(1,5)-gap)/2]
            assert sum(masses) == 1 and min(masses) > 0
            h = sum(p*d for p, d in zip(masses, (-1, -1, 1)))
            other = sum(p*d for p, d in zip(masses, (-1, 1, 1)))
            g = (h+other)/2
            assert h == -Fraction(1,5)-gap and g == -Fraction(1,5)+gap
            assert masses[1]/2 < Fraction(1, 200)**2
    print("threshold mismatch drops a true strong site at all three sizes")


def false_anchor():
    # On a clique, any extraneous anchor deletes a true singleton.
    for n in range(2, 11):
        for true in range(n):
            exact = 1 << true
            for padded in range(1 << n):
                if not padded & exact:
                    continue
                kept = (1 << n)-1
                for i in range(n):
                    if padded & (1 << i):
                        kept &= 1 << i
                assert bool(kept & exact) == (padded == exact)
    print("false positive in the anchor set can destroy the only witness")


def fractional():
    # P has all ordered unequal pairs on five vertices. Each pair occurs
    # in three directed cuts with two vertices on the left.
    u = set(range(5))
    sample = [set(c) for c in combinations(sorted(u), 2)]
    assert len(sample) == 10
    assert max(k*(5-k) for k in range(6)) == 6
    w = Fraction(10, 3)
    assert w == Fraction(20, 6)
    for i, j in product(u, repeat=2):
        hits = sum(i in c and j not in c for c in sample)
        assert hits == (3 if i != j else 0)
    # Dyadic sampler on 16 outcomes, six cuts of mass 2/16 and four of 1/16.
    floor = min(sum(Fraction(1+(k < 6), 16) for k, c in enumerate(sample)
                    if i in c and j not in c) for i in u for j in u if i != j)
    assert floor >= 1/(2*w)
    assert (1-floor)**27 + Fraction(1, 8) < Fraction(1, 3)
    print("fractional weight, minimum sampling mass", w, floor)


def thresholds():
    # Require all length ceilings and a blank code at powers of two.
    for n in list(range(1, 2001)) + [2**k+d for k in range(2, 257) for d in (-1, 0, 1)]:
        b = n.bit_length()
        t = 1 + isqrt((n-1)//b)
        assert (t-1)**2*b < n <= t*t*b
        assert (n//t)**2 <= n*b and (t*b)**2 <= 4*n*b
        assert (1 << b) > n
    print("bit and ceiling controls passed")


if __name__ == "__main__":
    exact()
    perturbed()
    false_anchor()
    fractional()
    thresholds()
