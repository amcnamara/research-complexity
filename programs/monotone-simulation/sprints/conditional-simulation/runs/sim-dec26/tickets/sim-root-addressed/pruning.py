"""Integer checks for the independent-pin coupling and simultaneous prefix test."""
from collections import Counter
from itertools import combinations, product
from math import comb, lcm
from random import Random


def sets(u, k):
    return list(map(frozenset, combinations(sorted(u), k)))


def pieces(u):
    return [s for i in range(len(u)+1) for s in sets(u, i)]


def product_law(u, qden):
    return {s: (qden-1)**(len(u)-len(s)) for s in pieces(u)}


def intersection(m, den, copies, target):
    u = frozenset(range(m))
    weights = product_law(u, den)
    law = Counter({u: 1})
    for _ in range(copies):
        nxt = Counter()
        for x, w in law.items():
            for y, z in weights.items():
                nxt[x & y] += w*z
        law = nxt
    assert law == product_law(u, den**copies)
    # Uniform thinning on success, unconditional redraw on shortage.
    scale = lcm(*(comb(j, target) for j in range(target, m+1)))
    count = Counter()
    for x, w in law.items():
        choices = sets(x if len(x) >= target else u, target)
        for y in choices:
            count[y] += w * (scale // len(choices))
    assert len(set(count.values())) == 1
    assert sum(count.values()) == scale * den**(m*copies)
    return len(count)


def union_extension(m, den):
    u = frozenset(range(m))
    weights = product_law(u, den)
    # Domain outside the fixed pins.
    law = Counter()
    for x, w in weights.items():
        for y, z in weights.items():
            law[x | y] += w*z
    for v in range(m+1):
        scale = lcm(*(comb(m-j, v-j) for j in range(v+1)))
        mass = Counter()
        short = 0
        for x, w in law.items():
            if len(x) > v:
                short += w
                continue
            choices = sets(u-x, v-len(x))
            for y in choices:
                mass[x | y] += w * (scale // len(choices))
        assert len(set(mass.values())) == 1
        assert sum(mass.values()) == scale * (den**(m*2) - short)
    return m+1


def supports(port, x):
    required, pairs = port
    if not required <= x:
        return set()
    choices = [[i for i, cond in enumerate(pair) if cond <= x] for pair in pairs]
    return set(product(*choices))


def trie_trial(rng, m, ports, depth):
    u = frozenset(range(m))
    tests = 5*[frozenset()] + 2*sets(u, 1) + sets(u, 2)
    calls = [(rng.choice(tests), [(rng.choice(tests), rng.choice(tests))
                                  for _ in range(depth)]) for _ in range(ports)]
    codes, prefixes = {}, {}
    for x in pieces(u):
        words = {(j, a) for j, port in enumerate(calls) for a in supports(port, x)}
        codes[x] = words
        prefixes[x] = {(j, a[:k]) for j, a in words for k in range(depth+1)}
    rows = sets(u, m-2)
    # No promise on rows containing all three coordinates.
    ordinary = [x for x in rows if not {0, 1, 2} <= x]
    count = Counter(p for x in rows for p in prefixes[x])
    threshold = 2*(len(rows)-len(ordinary)) + 1
    heavy = {p for p in count if count[p] >= threshold}
    for k in range(depth+1):
        hs = [p for p in heavy if len(p[1]) == k]
        load = sum(len(codes[x]) for x in ordinary)
        assert len(hs)*threshold <= 2*load
    boundary, saved, stack = set(), set(), [(i, ()) for i in range(ports)]
    while stack:
        key = stack.pop()
        j, word = key
        if key not in heavy:
            boundary.add(key)
        elif len(word) == depth:
            saved.add(key)
        else:
            stack.extend((j, word+(bit,)) for bit in (0, 1))
    assert len(boundary) + len(saved) <= ports + 2*len(heavy)
    covered = reused = discarded = 0
    for large in pieces(u):
        if boundary & prefixes[large]:
            discarded += 1
            continue
        for x in pieces(large):
            assert codes[x] <= saved
            covered += 1
            reused += len(codes[x]) > len({i for i, _ in codes[x]})
    return len(boundary), len(saved), covered, reused, discarded


if __name__ == "__main__":
    cases = thinned = extended = 0
    for m in range(2, 7):
        for den in (2, 5, 11):
            extended += union_extension(m, den)
            for copies, target in product((2, 3, 6), range(1, m+1)):
                thinned += intersection(m, den, copies, target)
                cases += 1
    print("intersection laws, choices, union extensions", cases, thinned, extended)
    rng = Random(79711)
    output = [trie_trial(rng, 6, 4, 4) for _ in range(300)]
    assert all(sum(col) > 0 for col in zip(*output))
    print("boundary, stored, subsets, multi-address, excluded", *map(sum, zip(*output)))
