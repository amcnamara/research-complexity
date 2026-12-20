"""Run python3.13 -B for local counting controls. No search over scores."""
from itertools import combinations, product
from math import comb, prod


def frame():
    checked = 0
    for p in (2, 3):
        base = list(combinations(range(4*p-1), 2*p-1))
        assert len(base) == comb(4*p-1, 2*p-1)
        sign = [tuple(1 if i in a else -1 for i in range(4*p)) for a in base]
        for i, a in enumerate(base):
            for j, b in enumerate(base):
                r = len(set(a) & set(b))
                dot = sum(x*y for x, y in zip(sign[i], sign[j]))
                assert dot == 4*(r - (p-1))
                poly = prod(r-h for h in range(p-1)) % p
                assert bool(poly) == (i == j or dot == 0)
                checked += 1
    return checked


def small():
    # Three colors with loops, 0 incompatible with 2.
    V, C = range(4), set(range(3))
    subsets = [set(i for i in V if s >> i & 1) for s in range(16)]
    edges = list(combinations(V, 2))
    schedules = 0
    controls = 0
    for flags in product((0, 1), repeat=len(edges)):
        E = [e for yes, e in zip(flags, edges) if yes]
        nbr = [{v for e in E if i in e for v in e if v != i} for i in V]
        alpha = max(len(S) for S in subsets if all(not S & nbr[i] for i in S))
        # Uniform intersection over selected large sets, arbitrary graph.
        for sets in ([S for S in subsets if len(S) >= 2],
                     [S for S in subsets if len(S) == 3 and 0 in S], subsets[1::3]):
            k = 3
            keep = sum(sum(i in S for S in sets)**k for i in V)
            drop = sum(sum(i in S and j in S for S in sets)**k for i, j in E)
            actual = [set.intersection(*x) for x in product(sets, repeat=k)]
            assert keep == sum(map(len, actual))
            assert drop == sum(sum(i in S and j in S for i, j in E) for S in actual)
            assert keep - drop <= alpha * len(sets)**k
            controls += 1
        for word in product(C, repeat=4):
            if any(abs(word[i]-word[j]) == 2 for i, j in E):
                continue
            for D in (1, 2, 3):
                palette = [set(C) for i in V]
                seen = set()
                while True:
                    cost = [sum(abs(word[i]-b) == 2
                                for j in nbr[i] for b in palette[j]) for i in V]
                    if max(cost) < D:
                        break
                    i = cost.index(max(cost))
                    assert i not in seen
                    seen.add(i)
                    for j in nbr[i]:
                        palette[j] = {b for b in palette[j] if abs(word[i]-b) != 2}
                assert len(seen)*D <= 12
                exc = []
                for i in V:
                    # Reconstruction does not require the order of deletion.
                    assert palette[i] == {b for b in C if
                        all(abs(word[j]-b) != 2 for j in nbr[i] & seen)}
                    assert word[i] in palette[i]
                    if sum(palette[j] == palette[i] for j in nbr[i]) < D:
                        exc.append(i)
                    else:
                        allowed = [a for a in palette[i]
                                   if all(abs(a-b) != 2 for b in palette[i])]
                        assert word[i] in allowed and len(allowed) <= 2
                for R in palette:
                    assert sum(palette[i] == R for i in exc) <= D * alpha
                schedules += 1
    return controls, schedules


print("Frame pairs", frame())
print("Intersections and palette runs", small())
