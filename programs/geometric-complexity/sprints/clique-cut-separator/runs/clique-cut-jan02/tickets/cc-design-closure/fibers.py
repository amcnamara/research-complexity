"""Three hidden laws, one proper-image input. Direct physical prefix tests."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def g(n):
    return (n-1)*(n-2)//2


def trial(bias):
    r = 3
    m, q = 3*r+2, r+2
    R, t, f = 2*m, m+1, 3*m-1
    a, c = 0, 1
    markers = list(range(t))
    plus = list(range(t, t+2*m, 2))
    endpoints = list(range(t, t+2*m))
    labels = markers+endpoints
    groups = [plus[i:i+3] for i in (0, 3, 6)]
    controls = plus[9:]
    center = [[(i,) for i in markers], list(combinations(markers, 2)),
              list(product(markers, endpoints)),
              [(i, i+1, j) for i in plus for j in endpoints if j not in (i, i+1)]]
    E = r*(r-1)*f*(f-1)
    # Reduced dilation with enough mass for every subtraction.
    A = 128*E*4*t*(t-1)*2*m*(2*m-2)*f*(f-1)
    law = Counter()
    for group in center:
        assert A % (4*len(group)) == 0
        for word in group:
            law[frozenset(word)] += A//(4*len(group))
    for x in product(range(3), repeat=r):
        weight = E*(1+(bias*(-1)**sum(x) if 2 not in x else 0))
        chosen = [group[i] for group, i in zip(groups, x)]+controls
        law[frozenset(chosen)] += weight
        for i in chosen:
            law[frozenset([a, i])] -= weight
        law[frozenset([a])] += (q-1)*weight
        law[frozenset([a, c])] += weight
        law[frozenset([c])] -= weight
    assert sum(law.values()) == A and min(law.values()) >= 0
    counts, losses = Counter(), Counter()
    origin = set(markers+endpoints[1::2])
    filler_pairs = 0
    to_filler = Counter()
    for atom, w in law.items():
        needed = R-len(atom)
        filler_pairs += w*comb(needed, 2)
        for j in atom:
            to_filler[j] += w*needed
        initial = g(len(atom & origin))
        for n in range(len(atom)+1):
            for subset in combinations(atom, n):
                key = frozenset(subset)
                counts[key] += w
                losses[key] += w*initial
    row = {}
    for i, j in combinations(labels, 2):
        row[i, j] = counts[frozenset([i, j])]
    for i in labels:
        assert to_filler[i] % f == 0
        row[i, -1] = to_filler[i]//f
    assert filler_pairs % comb(f, 2) == 0
    row[-2, -1] = filler_pairs//comb(f, 2)
    assert min(row.values()) > 0
    assert all(counts[frozenset([i])] == A//(2*m) for i in endpoints)

    def mixed(prefix, i, j):
        return sum((-1)**(u+v)*counts[prefix | {i+u, j+v}]
                   for u, v in product((0, 1), repeat=2))

    # Weights are in root mass units, clearing the singleton factors.
    readings = 0
    empty = frozenset()
    assert losses[empty] == 27*E
    for G, H, I in permutations(groups):
        for i, j, k in product(G, H, I):
            for prefix in (empty, frozenset([i])):
                pos, neg = prefix | {j}, prefix | {j+1}
                assert counts[pos] > 0 and counts[neg] > 0
                assert losses[neg] == 0
                assert losses[pos] == mixed(prefix, j, controls[0])
                assert mixed(neg, j, k) == 0
                assert mixed(pos, j, k) == mixed(prefix, j, k)
                assert mixed(pos, controls[0], k) == mixed(prefix, j, k)
                assert mixed(pos, controls[0], k) == counts[pos | {controls[0], k}]
                readings += 1
            assert mixed(frozenset([i]), j, k) == counts[frozenset([i, j, k])]
            assert mixed(empty, i, j) == 3*E
    return row, counts[frozenset(group[0] for group in groups)]//E, readings


if __name__ == "__main__":
    trials = [trial(b) for b in (-1, 0, 1)]
    assert trials[0][0] == trials[1][0] == trials[2][0]
    assert [t[1] for t in trials] == [0, 1, 2]
    print("One positive input, three possible triples,",
          sum(t[2] for t in trials), "paired prefix tests")
