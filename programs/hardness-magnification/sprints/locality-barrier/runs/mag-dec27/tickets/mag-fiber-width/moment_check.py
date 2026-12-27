"""Finite checks for the earlier-count bracketing and nested path comparisons."""
from collections import Counter
from fractions import Fraction as F
from functools import reduce
from itertools import combinations, product
from math import comb, prod
from operator import xor


def bracket():
    # A small example outside the word/length scaling, with a genuine parity
    # dependency across six words. Bracketing itself needs no birthday bound.
    histogram = Counter()
    for bias, *inputs in product(range(2), *([range(8)]*5)):
        data = tuple(inputs)
        words = data + (reduce(xor, data) ^ bias,)
        earlier = [words[:i].count(value) for i, value in enumerate(words)]
        symmetric = [1]
        for v in earlier:
            symmetric = [x + v*y for x, y in zip(symmetric+[0], [0]+symmetric)]
        partial = 0
        distinct = int(len(set(words)) == len(words))
        for j, coeff in enumerate(symmetric):
            partial += (-1)**j * coeff
            assert (-1)**j * (partial - distinct) >= 0
            histogram[j] += coeff
        assert partial == distinct
        histogram["distinct"] += distinct
    # Five-wise uniformity suffices here for J=2.
    for j in range(3):
        full = sum(prod(F(i, 8) for i in subset)
                   for subset in combinations(range(6), j))
        assert F(histogram[j], 2*8**5) == full
    assert histogram["distinct"] > 0
    print("bracket inputs", 2*8**5, "orders", 7, "distinct", histogram["distinct"])


def path_checks():
    m, Q, W = 4, 16, 4
    rho = F(Q, Q-m+1)
    pairs = list(combinations(range(m), 2))
    endpoints = [(1 << i) | (1 << j) for i, j in pairs]
    subsets = [tuple(s) for t in range(W+1) for s in combinations(range(W), t)]
    single_pairs = [s for s in subsets if 1 <= len(s) <= 2]
    # First parity at one word. The answer chooses whether a second
    # position is read. F_T here is the actual joint support of the paths.
    leaves = Counter()
    equal = Counter()
    true_mass = Counter()
    new_internal = Counter()
    cap = Counter()
    planted_good = Counter()
    for words in product(range(Q), repeat=m):
        repeats = [e for e, (i, j) in enumerate(pairs) if words[i] == words[j]]
        if len(repeats) > 1:
            continue
        paths = []
        used = []
        for i in range(W):
            bit = words[i] & 1
            other = (i+1) % m if bit else i
            answer = ((words[other] >> 1) ^ (words[i] >> 2)) & 1
            paths.append(2*bit + answer)
            used.append((1 << i) | (1 << other))
        hit = [p in (0, 3) for p in paths]
        cover = {s: reduce(int.__or__, (used[i] for i in s), 0) for s in subsets}
        active = {s for s in subsets if all(hit[i] for i in s)}
        for s in subsets:
            key = (s, tuple(paths[i] for i in s), cover[s])
            cap[s] = max(cap[s], comb(cover[s].bit_count(), 2))
            if not repeats:
                leaves[key] += 1
            else:
                equal[key, repeats[0]] += 1
        if not repeats:
            true_mass.update(active)
            continue
        e = endpoints[repeats[0]]
        internal = {s for s in subsets if cover[s] & e == e}
        good = all(s not in internal or s not in active for s in single_pairs)
        for s in active:
            if good:
                planted_good[s] += 1
            if s not in internal:
                for j in range(W):
                    extension = tuple(sorted(set(s) | {j}))
                    if extension in internal:
                        new_internal[s, j] += 1
    all_keys = set(leaves) | {key for key, _ in equal}
    external = 0
    for key in all_keys:
        for index, e in enumerate(endpoints):
            if (key[2] & e) != e:
                assert Q * equal[key, index] == rho * leaves[key]
                external += 1
    transitions = 0
    for s in subsets:
        for j in set(range(W)) - set(s):
            extension = tuple(sorted(set(s) | {j}))
            assert Q * new_internal[s, j] <= 2 * cap[extension] * true_mass[s]
            transitions += 1
        q = F(Q * planted_good[s], len(pairs))
        if len(s) <= 2:
            assert q <= rho * true_mass[s]
        if len(s) == 3:
            assert q <= rho * true_mass[s] + 2*F(cap[s], len(pairs))*true_mass[s[:2]]
    assert planted_good[()] > 0 and sum(new_internal.values()) > 0
    print("unique and distinct lists", true_mass[()] + sum(equal[key, i]
          for key in all_keys if not key[0] for i in range(len(pairs))),
          "external leaf/pair checks", external, "transitions", transitions,
          "good unique", planted_good[()])


def penalties():
    W = 5
    triples = list(combinations(range(W), 3))
    cases = 0
    for values in product(range(2), repeat=W):
        active = tuple(i for i in range(W) if values[i])
        for mask in range(1 << len(triples)):
            allowed = {edge for i, edge in enumerate(triples) if (mask >> i) & 1}
            cost = (len(active)-3)**2 + sum(prod(values[i] for i in edge)
                                            for edge in triples if edge not in allowed)
            assert (cost == 0) == (active in allowed)
            cases += 1
    print("weight-three pattern and allowed-family pairs", cases)


if __name__ == "__main__":
    bracket()
    path_checks()
    penalties()
