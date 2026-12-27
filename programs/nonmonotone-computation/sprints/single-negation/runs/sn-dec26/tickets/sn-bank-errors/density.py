"""Exact integer checks for (11)-(15). No randomness or external libraries."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def transitions(degree):
    # Two specified incident bits. Each of four cells has D/4 words.
    # The sign sum in each cell specifies all relevant local moments.
    D = 1 << degree
    h = D // 4
    values = range(-h, h+1, 2)
    triples = set()
    for pp, pm, mp, mm in product(values, repeat=4):
        x = pp + pm + mp + mm
        a = abs(pp + pm - mp - mm)
        c = abs(pp - pm + mp - mm)
        assert a + abs(x) <= D and c + abs(x) <= D and a+c <= D
        triples.add((x, a, c))

    def ok(x, b):
        return 3*x > -D and 2*b <= D+x

    sources = {(x, b) for x, _, b in triples if ok(x, b)}
    assert (D, 0) in sources and (-D, 0) not in sources
    allowed = 0
    for x, b in sources:
        for y, a, c in triples:
            if 3*(x*y+b*a) > D*D:
                assert ok(y, c)
                allowed += 1
    print("degree", degree, "local triples", len(triples),
          "source states", len(sources), "allowed transitions", allowed)


def gadget(bits):
    # Substitute three-edge paths into a K4. Enumerate all actual port
    # words and count opposite-endpoint pairs by (report, anchor color).
    inc = {i: [] for i in range(4)}
    edges, label = [], {i: (lambda word, i=i: i) for i in range(4)}
    size = 1 << bits

    def link(v, w, kind):
        edges.append((v, w, kind))
        inc[v].append(w)
        inc[w].append(v)

    def junction(left, right, word):
        # First bit is central, second is outer and the rest are leaves.
        flag = sum(q << j for j, q in enumerate(word[2:])) < size//3
        return left if word[0] or flag else right

    for u, v in combinations(range(4), 2):
        i, j = len(inc), len(inc)+1
        inc[i], inc[j] = [], []
        link(i, j, "central")
        link(u, i, "outer")
        link(j, v, "outer")
        for p, near, far in ((i, u, v), (j, v, u)):
            label[p] = lambda word, a=near, b=far: junction(a, b, word)
            for _ in range(bits):
                w = len(inc)
                inc[w] = []
                link(p, w, "leaf")
                label[w] = lambda word, a=near: a

    counts = {(v, w): Counter() for v in inc for w in inc[v]}
    colors = Counter()
    for v, local in inc.items():
        for word in product((0, 1), repeat=len(local)):
            col = label[v](word)
            colors[col] += 1
            for w, z in zip(local, word):
                counts[v, w][z, col] += 1
    p = Fraction(size//3, size)
    density = {}
    for v, w, kind in edges:
        total = hits = 0
        for (a, c), i in counts[v, w].items():
            for (b, d), j in counts[w, v].items():
                if a != b:
                    total += i*j
                    hits += (c == d)*i*j
        assert total == 1 << (len(inc[v])+len(inc[w])-1)
        f = Fraction(hits, total)
        assert f == (1-p if kind == "central" else (1+p)/2)
        density[kind] = f
    assert min(density.values()) < Fraction(2, 3)
    print("leaves", bits, "vertices", len(inc), "ports", sum(colors.values()),
          "outer", density["outer"], "central", density["central"],
          "leaf", density["leaf"])


if __name__ == "__main__":
    for d in range(2, 7):
        transitions(d)
    for k in (1, 2, 4, 6, 8, 10):
        gadget(k)
