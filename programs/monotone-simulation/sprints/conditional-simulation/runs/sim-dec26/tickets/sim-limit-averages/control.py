"""Finite tests of positive decoding, the K5 control and the overlap game."""
from itertools import combinations
from math import comb
from random import Random

rng = Random(73)


def degrees(V, edges):
    deg = [0]*V
    for i, j in edges:
        deg[i] += 1
        deg[j] += 1
    return deg


def positive_decoder(V, t, pos):
    c = t//2 - (V+1)//2
    d = degrees(t, pos)
    a = [int(x >= c) for x in d]
    q = [int(x >= c+V) for x in d]
    assert sum(a) == c+V and sum(q) == c
    # These are sums of the other wires, computed directly at each position.
    outside = [sum(q[:i]+q[i+1:]) >= c for i in range(t)]
    data = [a[i] and outside[i] for i in range(t)]
    left = [sum(data[:i]) for i in range(t)]
    right = [sum(data[i+1:]) for i in range(t)]
    slots = [[i for i in range(t)
              if data[i] and left[i] >= j and right[i] >= V-1-j] for j in range(V)]
    assert all(len(slot) == 1 for slot in slots)
    return {(j, k) for j, k in combinations(range(V), 2)
            if any((x, y) in pos for x in slots[j] for y in slots[k])}


def check_pads():
    count = 0
    for V, factor in [(5, 10), (6, 10), (9, 8), (5, 128)]:
        t = factor*V
        c = t//2 - (V+1)//2
        A = range(V, V+c)
        fixed = set(combinations(A, 2)) | {(i, j) for i in range(V) for j in A}
        fixed |= {(i, i+c) for i in A}
        free = [(i, j) for i in A for j in range(V+c, t)
                if i != V+(j-V-c+1) % c and (i, j) not in fixed]
        rng.shuffle(free)
        for j in (0, len(free)//3, len(free)//2, len(free)):
            for r in (0, comb(V, 2)//2, comb(V, 2)):
                G = set(rng.sample(list(combinations(range(V), 2)), r))
                perm = rng.sample(range(t), t)
                def move(e):
                    return tuple(sorted((perm[e[0]], perm[e[1]])))
                pos = {move(e) for e in fixed | G | set(free[:j])}
                indices = sorted(perm[:V])
                expected = {tuple(indices.index(i) for i in move(e)) for e in G}
                assert positive_decoder(V, t, pos) == expected
                count += 1
    return count


def check_cliques():
    tested = 0
    for V in range(100, 4097):
        Q = comb(V, 2)
        k = (V+1)//2
        bound = comb(k, 5)
        assert (2**10)*comb(V, 5) < (3**10)*bound
        assert comb(k+1, 5) - 2*comb(k-1, 3) > bound
        base = comb(k+1, 2) - 2
        assert base*3 <= Q and (base+(V-k-1)*(k-2))*3 >= 2*Q
        for b in sorted({4, 5, V//20, V//16, V//12}):
            f = k-(b+1)//2
            assert comb(f, 5) + b*comb(f, 4) > bound
            tested += 1
    return tested


def tags():
    checked = 0
    for l in range(4, 66, 2):
        V = 2*l
        r = comb(V, 2)//2
        core = set(combinations(range(l), 2))
        spare = list(combinations(range(l, V), 2))
        cross = {(i, j) for i in range(l) for j in range(l, V)}
        for j in range(1, l//2+1):
            g = core | {(x, y) for x, y in cross if x < j} | set(spare[:l*l//2-j*l])
            assert len(g) == r and degrees(V, g).count(V-1) == j
            if j <= l//4:
                h = cross - {(i % j, l+i) for i in range(l//2)}
                d = degrees(V, h)
                assert len(h) == r and max(d) == l
                assert sum(a < l for a in d) == j + l//2
            checked += 1
    return checked


if __name__ == "__main__":
    print("decoder placements", check_pads())
    print("K5 count and capacity checks", check_cliques())
    print("tag counts", tags())
