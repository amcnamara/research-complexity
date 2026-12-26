"""Finite controls for equal-weight modules, the prefix shift and the wedge gap."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, perm


def patterns():
    # Outside vertex 6 sees every internal vertex. Vertex 7 sees none.
    yes = {(0, 1), (0, 2), (1, 2)}
    no = {(0, 1), (2, 3), (4, 5)}
    outside = {(6, i) for i in range(6)} | {(6, 7)}
    observations = [[(0, 1)], [(0, 1), (0, 2)], [(0, 1), (2, 3)],
                    [(0, 1), (1, 2), (2, 3)], [(0, 1), (0, 2), (0, 3)]]
    for edges in observations:
        counts = [Counter(), Counter()]
        bad = 0
        for p in permutations(range(8)):
            translated = [(p[i], p[j]) for i, j in edges]
            if sum(max(e) < 6 for e in translated) > 1:
                bad += 1
            for index, graph in enumerate([yes, no]):
                marked = tuple((a, b) in outside or (b, a) in outside or
                               tuple(sorted((a, b))) in graph for a, b in translated)
                counts[index][marked] += 1
        variation = sum((counts[0] - counts[1]).values())
        bound = sum(perm(6, d)*perm(8-d, 8-d)
                    for a, b in combinations(edges, 2)
                    for d in [len(set(a+b))])
        assert variation <= bad <= bound
    return len(observations)*perm(8, 8)


def shifts():
    cases = 0
    # Minimal passing internal prefix can only decrease as outside grows.
    for h in range(1, 8):
        for wall in combinations(range(2*h+2), h):
            cutoffs = [x-i for i, x in enumerate(wall)][::-1]
            for shift in range(1, h+2):
                assert sum(i < c <= i+shift for i, c in enumerate(cutoffs)) <= shift
                cases += 1
    return cases


def wedges():
    for r in range(2, 49):
        k = 2*r
        yes = set(combinations(range(k), 2))
        no = {(i, k+(i+d) % k) for i in range(k) for d in range(r-1)}
        no.update((i, k+(i+r-1) % k) for i in range(r))
        assert len(yes) == len(no)
        def pairs(g):
            return sum(comb(d, 2) for d in Counter(v for e in g for v in e).values())
        assert pairs(yes)-pairs(no) == 2*r*r*(r-1)
    return r-1


if __name__ == "__main__":
    print("placements, prefix cases, wedge pairs", patterns(), shifts(), wedges())
