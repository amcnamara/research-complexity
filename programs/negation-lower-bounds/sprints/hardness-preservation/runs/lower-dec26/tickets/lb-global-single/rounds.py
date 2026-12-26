"""Finite controls for the projections, off-image outputs and balanced padding."""
from itertools import combinations, permutations, product
from math import comb
from labels import frame, decode


def control_checks():
    count = 0
    for V in (80, 81, 127, 128, 129, 200, 201):
        length = (V-1).bit_length()
        v = V-8*length-2
        _, _, codes = frame(v, length, set())
        k = (V+1)//2
        graph = [set(range(k))-{i} if i < k else set() for i in range(V)]
        assert not decode(graph, codes, list(range(V)))[2]
        # The complete (k-1)-partite case.
        graph = [{j for j in range(V) if (i-j) % (k-1)} for i in range(V)]
        assert len(decode(graph, codes, list(range(V)))[2]) == comb(v, 2)
        count += 2
    print("Opposite off-image outputs", count)


def panel_checks():
    total = hits = 0
    for u, p in ((4, 3), (5, 3), (5, 4)):
        positions = list(combinations(range(p), 2))
        choices = list(combinations(range(u), 2))
        good = [set() for _ in positions]
        for i, j in combinations(range(len(positions)), 2):
            for a, b in product(choices, repeat=2):
                assignment = list(zip(positions[i], a))+list(zip(positions[j], b))
                if all(((s < t) == (z < w)) for (s, z), (t, w) in product(assignment, repeat=2)):
                    good[i].add((j, a, b))
        def extend(seq):
            if len(seq) == len(positions):
                return [seq]
            return [f for option in choices
                    if all((len(seq), a, option) in good[i] for i, a in enumerate(seq))
                    for f in extend(seq+(option,))]
        accepted = extend(())
        wanted = [tuple(combinations(data, 2)) for data in combinations(range(u), p)]
        assert sorted(accepted) == sorted(wanted)
        hits += len(accepted)
        for word in range(1 << len(choices)):
            present = {a for j, a in enumerate(choices) if word >> j & 1}
            assert any(set(q) <= present for q in accepted) == any(set(q) <= present for q in wanted)
            total += 1
    print("Compatible tuples and data words", hits, total)


def balanced_checks():
    rectangles = matchings = 0
    for h in range(2, 9):
        old = tuple(range(h))
        dummy = tuple(range(h, 2*h-1))
        for a in range(1, h+1):
            for S in combinations(old, a):
                for T in combinations(old, h+1-a):
                    L = S+dummy[:h-a]
                    R = T+dummy[h-a:]
                    assert len(L) == len(R) == h
                    assert not (set(L) & set(R) & set(dummy))
                    assert {(x, y) for x, y in product(L, R) if x < h and y < h} == set(product(S, T))
                    rectangles += 1
        for m in permutations(old):
            n = 2*h-1
            extended = m+dummy
            assert set(extended) == set(range(n))
            assert all(extended[j] == j for j in dummy)
            matchings += 1
    print("Padded Hall rectangles, padded permutations", rectangles, matchings)


def round_checks():
    count = 0
    for v in range(12, 501):
        k = (v+1)//2
        for h in range(2, 1+v//12):
            a, t = v//4, v//(12*h)
            assert a+t*(3*h)+k-h-1 <= v
            assert 192*a*t*h >= v*v
            n = 2*h-1
            b = (v-k+n+1)//(2*n)
            assert 2*n*b+k-n-1 <= v
            assert n+1 == 2*h
            count += 1
    print("Host capacities", count)


if __name__ == "__main__":
    control_checks()
    panel_checks()
    balanced_checks()
    round_checks()
