"""Checks for context variation, the sampling lemma and one shared product list."""
from fractions import Fraction as F
from itertools import combinations, product, permutations
from random import Random
from switch import rank, edge


def bernoulli(vectors):
    # Compute the maximum density subset. Integrate the rank deficit exactly.
    n = len(vectors)
    idx = list(range(n))
    subsets = [x for i in range(n+1) for x in combinations(idx, i)]
    ranks = {a: rank([vectors[j] for j in a]) for a in subsets}
    big = max(subsets[1:], key=lambda a: F(len(a), ranks[a]))
    s, d = len(big), ranks[big]
    deficit = miss = F(0)
    for a in subsets:
        if not set(a) <= set(big):
            continue
        outside = sum(ranks[tuple(sorted((*a, j)))] > ranks[a] for j in big if j not in a)
        assert outside*d >= s*(d-ranks[a])
        deficit += F(7**(s-len(a)), 8**s) * (d-ranks[a])
        miss += F(3**(s-len(a)), 4**s) * outside
    assert deficit <= d*(1-F(1, 8*d))**s
    assert miss <= 8*deficit
    return len(subsets)


def triangle():
    tests = 0
    for bits in product(range(2), repeat=6):
        it = iter(bits)
        A = [[1 if i == j else next(it) for j in range(3)] for i in range(3)]
        expected = sum(F(1, sum(a)) for a in A)
        total = 0
        for p in permutations(range(3)):
            q = [i for j, i in enumerate(p) if not any(A[i][a] for a in p[:j])]
            assert rank([A[i] for i in q]) == len(q)
            total += len(q)
        assert 6*expected == total and rank(A)*sum(map(sum, A)) >= 9
        tests += 1
    return tests


def word_data(packed):
    # Actual r=3 edge labels, pins 6 and 7, shortened width. The
    # ordinary completion has variable-pin weights two, encoded 3-1.
    cells = [(((2*i, 2*j), (2*i+1, 2*j+1)),
              ((2*i, 2*j+1), (2*i+1, 2*j)))
             for i, j in combinations(range(3), 2)]
    words = list(product(range(2), repeat=3))
    contexts = list(product(range(3), range(2)))
    edges = list(combinations(range(9), 2))
    varying = {e for cell in cells for side in cell for e in side}
    tag = {edge(i, p) for i in range(6) for p in (6, 7)}
    order = [v for v in product(edges, (0, 1), range(4))]
    special = [(e, 0, 0) for e in sorted(tag)]
    middle = [a for a in order if a not in special]
    Random(5).shuffle(middle)
    order = special[:6] + middle + special[6:]
    data = {}
    for c, z in product(contexts, words):
        a, b = cells[c[0]][c[1]][0]
        v = dict.fromkeys(edges, 0)
        for cell, j in zip(cells, z):
            for x, y in cell[j]:
                v[x, y] = 1
                for i in (x, y):
                    v[i, 6] += 1
        for i in (a, b):
            v[i, 6] -= 1
            v[i, 7] += 1
        if packed:
            fields = sorted(edges, key=lambda e: e in varying)
            digit = [int(k) for e in fields for k in f"{16+v[e]:05b}"]
            data[c, z] = [digit[0]]+[int(x == y) for x, y in zip(digit, digit[1:])]
        else:
            def bit(e, sign, j):
                neg = int(e[1] == 6 and e[0] < 6)
                return ((neg if sign else v[e]+neg) >> j) & 1
            data[c, z] = [bit(*u) for u in order]
    return contexts, words, data


def check(packed, size, eps):
    ctx, words, W = word_data(packed)
    l = len(next(iter(W.values())))
    radii, f = {}, {}
    for k, x in W.items():
        value = 0
        a = []
        for j, bit in enumerate(reversed(x)):
            r = (1 << j)+value
            value = (2*bit-1)*r
            a.append(r)
        radii[k], f[k] = a[::-1], value
    sources = [(c,z) for c,z in W if z[c[0]] == c[1]]
    targets = [(c,z) for c,z in W if z[c[0]] != c[1]]
    # Each digit is fixed, tag-only or attached to exactly one switch.
    index = {}
    for j in range(l):
        on = [i for i in range(3) if W[ctx[0], words[0]][j] !=
              W[ctx[0], tuple(int(i == a) for a in range(3))][j]]
        assert len(on) <= 1
        index[j] = on[0] if on else None
    batches = [list(range(i, min(i+size, 3))) for i in range(0, 3, size)]
    batch = {c: next(B for B in batches if c[0] in B) for c in ctx}
    counts = [sum(v == i for v in index.values()) for i in range(3)]
    assert min(counts) >= 1
    table = {}
    paid = set()
    for (c,z), (d,v) in list(product(sources, targets))+[
            ((c,z), (c,v)) for c,z,v in product(ctx, words, words)]:
        x, y = W[c,z], W[d,v]
        B = batch[c]
        same = all(z[i] == v[i] for i in B)
        hb = sum(counts[i] for i in B if z[i] != v[i])
        outside = sum(a != b for j,(a,b) in enumerate(zip(x,y))
                      if index[j] is not None and index[j] not in B)
        tags = sum(a != b for j,(a,b) in enumerate(zip(x,y)) if index[j] is None)
        terms = [hb - eps*(not same), outside, tags - eps*(c != d), eps*(c != d)*(not same)]
        assert min(terms) >= 0
        for j,(a,b) in enumerate(zip(x,y)):
            if a == b:
                continue
            r, s = radii[c,z][j], radii[d,v][j]
            terms.extend([(r-1)*s,s-1])
        assert min(terms) >= 0
        total = sum(terms)
        target = (f[c,z]-f[d,v])**2//4 - eps
        assert total-target == eps*(c == d and same)
        if (c,z) in sources and (d,v) in targets:
            assert total == target
            paid.add((c,z,d,v))
        if c == d:
            table[c,z,v] = total-target
    # Rank computed directly on one copy of every completed pair.
    errors = [[table[c,z,v]
               for z,v in product(words,repeat=2)] for c in ctx]
    assert rank(errors) == len(batches)
    return len(paid), len(table)


if __name__ == "__main__":
    rng = Random(18)
    print("Sample subsets", sum(bernoulli([[1]+[rng.randrange(2) for _ in range(3)]
                                         for _ in range(7)]) for _ in range(24)))
    print("Triangular tests", triangle())
    print("Prescribed entries and completion checks", *map(sum, zip(*(check(f,b,e) for f,b,e in product(
        [False,True], [1,2,3], [F(1),F(1,2**141)])))))
