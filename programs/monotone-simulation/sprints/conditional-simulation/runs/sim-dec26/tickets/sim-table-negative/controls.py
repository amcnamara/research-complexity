"""Control the enabled proof and correlated-address examples, (13)-(17)."""
from itertools import combinations, product, permutations
from collections import defaultdict
from random import Random
from fractions import Fraction
from math import comb, factorial


def enabled():
    edges = list(combinations(range(6), 2))
    cliques = [set(combinations(s, 2)) for s in combinations(range(6), 3)]
    used = cliques[0]
    free = [e for e in edges if e not in used]
    total = yes = special = 0
    for j in [1, 2]:
        p, q, c, d = [free[i*j:(i+1)*j] for i in range(4)]
        a = used | set(p + q)
        markers = set(c+d)
        w = len(a) + j
        assert 3 * w >= len(edges) and 3 * w <= 2*len(edges)
        # In the one-overlap test only this graph has no short genuine proof.
        y0 = a | set(c)
        short_masks = {}
        for word in combinations(edges, w):
            total += 1
            y = set(word)
            witnesses = [s for s in cliques if s <= y]
            if not witnesses:
                continue
            yes += 1
            # L has to use all absent negatives, since at an absent label
            # the positive literal is unavailable even on enabled signs.
            assert len(edges) - w > j
            if not (y - y0 or y0 - y):
                assert y == y0 and any((y0 - s) for s in witnesses)
            b0 = bool(y-(a | markers) or any({c[i], d[i]} <= y for i in range(j)))
            found = set()
            for choices in product([False, True], repeat=j):
                pos = {e for i, reverse in enumerate(choices)
                       for e in ((q[i], d[i]) if reverse else (p[i], c[i]))}
                neg = frozenset(p[i] if reverse else q[i] for i, reverse in enumerate(choices))
                if pos <= y and neg.isdisjoint(pos) and any(neg.isdisjoint(s) for s in witnesses):
                    found.add((neg, frozenset(pos)))
            assert b0 or found
            if b0:
                continue
            special += 1
            assert len(found) == 1 and used <= y
            neg, pos = next(iter(found))
            assert neg <= y and len(neg) == j
            # An override changing either member of a pair incorrectly
            # loses a necessary literal, regardless of all other overrides.
            possible = {frozenset(t) for n in range(2*j+1)
                        for t in combinations(p+q, n)
                        if neg.issubset(t) and pos.isdisjoint(t)}
            assert possible == {neg} and neg not in short_masks
            short_masks[neg] = word
        assert len(short_masks) == 2**j
    print('native low graphs, yes, forced overrides', total, yes, special)


def pivotal():
    tests = 0
    for k in range(4, 9):
        a, b = range(k), range(k, 2*k)
        left, right = set(combinations(a, 2)), set(combinations(b, 2))
        d = len(left)
        cross = list(product(range(k-2), b))
        y = left | set(cross[:d])
        assert len(y) == 2*d
        cliques = [set(combinations(s, 2)) for s in combinations(range(2*k), k)]
        assert [s for s in cliques if s <= y] == [left]
        for e in left:
            lost = (y-{e}) | {cross[d]}
            test = (left-{e}) | right | {cross[0]}
            assert len(lost) == len(test) == 2*d and right <= test
            assert not any(c <= lost for c in cliques)
            tests += 1
    print('pivotal and revealing pairs', tests)


def pairs():
    # An exact tiny model of the set pairs. Each data block has two
    # left vertices and one right vertex. Different blocks are joined.
    d = 2
    v = 6
    cliques = [frozenset((s, 2, 3+t, 5)) for s, t in product(range(2), repeat=d)]
    seen = defaultdict(int)
    for perm in permutations(range(v)):
        first = frozenset(perm[:2*d])
        for c in cliques:
            if c == first:
                seen[c] += 1
    assert len(seen) == len(cliques)
    assert all(n * comb(v, 2*d) == factorial(v) for n in seen.values())
    # Test the prediction inequality exactly using arbitrary nonuniform
    # joint laws. Conditioning and averaging have different denominators.
    rng = Random(172)
    checks = 0
    for k, b in [(2, 3), (3, 4), (5, 2), (6, 3)]:
        events = list(product(range(b), repeat=k))
        for _ in range(80):
            mass = {z: rng.randrange(0, 9) for z in events}
            total = sum(mass.values())
            support = sum(x > 0 for x in mass.values())
            best = []
            for i in range(k):
                row = defaultdict(lambda: [0]*b)
                for z, n in mass.items():
                    row[z[:i]][z[i]] += n
                best.append(Fraction(sum(map(max, row.values())), total))
            assert max(best)**k * support >= 1
            checks += 1
    print('permutations, prediction laws', factorial(v), checks)


if __name__ == "__main__":
    enabled()
    pivotal()
    pairs()
