"""Finite labelled-graph control for the change of row order.

The packets use a seven-cycle with four ports and a side leaf. They are
a small probe of the named transfer, not a simulation of the compiler.
"""

from collections import Counter
from itertools import product
from random import Random

R, K = 3, 3
B = K*(2*R+1)
A, H, S = 32, 61, 127
WIDTH = 9
assert B + 2*R < H and A > R and A+H+B+R < S and S-H > 2*B+1


def switch(m, y):
    if A <= y < A+m:
        return y+H
    if A+H <= y < A+H+m:
        return y-H
    return y


def offset(y):
    return y - (A if y <= A+B+R else A+H)


def pick(positions):
    blocked = set()
    for y in positions:
        z = offset(y)
        blocked.update(range(z-R, z+R+1))
    return next(m for m in range(B+1) if m not in blocked)


def make_labels(rng):
    out = []
    for x in range(WIDTH):
        names = list(range(x*S, (x+1)*S))
        rng.shuffle(names)
        out.append(names)
    return out


def paired(labels, m):
    return [[col[switch(m, y)] for y in range(S)] for col in labels]


def graph(labels, colors, split):
    adj = [set() for _ in range(8*S*WIDTH)]

    def edge(i, j):
        assert i != j and i not in adj[j]
        adj[i].add(j)
        adj[j].add(i)

    for x, col in enumerate(labels):
        for y, name in enumerate(col):
            first = 8*name
            for a in range(7):
                edge(first+a, first+(a+1) % 7)
            edge(first+7, first+4+colors[x][y])
            edge(first+1, 8*labels[(x+1) % WIDTH][y]+3)
            z = (y+1) % S
            if split and z in (A, A+H):
                z = 2*A + H - z
            edge(first+2, 8*col[z])
    assert max(map(len, adj)) == 3
    return adj


def ball(g, i):
    inside, frontier = {i}, {i}
    for _ in range(R):
        frontier = set().union(*(g[v] for v in frontier)) - inside
        inside.update(frontier)
    edges = frozenset((v,w) for v in inside for w in g[v] if v < w and w in inside)
    return frozenset(inside), edges, any(v in frontier and w in frontier for v,w in edges)


def check():
    rng = Random(135)
    colors = [[rng.randrange(2) for _ in range(S)] for _ in range(WIDTH)]
    for col in colors:
        col[A+H:A+H+B] = col[A:A+B]
    labels = make_labels(rng)
    original = graph(labels, colors, False)
    old = [ball(original, v) for v in range(len(original))]
    used, boundary = 0, 0
    position = {label:y for col in labels for y, label in enumerate(col)}
    for m in range(B+1):
        changed = paired(labels, m)
        assert labels == paired(changed, m)
        g = graph(changed, colors, True)
        for v in range(len(original)):
            y = position[v//8]
            assert offset(y) == offset(switch(m, y))
            if abs(offset(y)-m) > R:
                assert old[v] == ball(g, v)
                used += 1
                boundary += old[v][2]

    # All ordered triples, including repeats, potential overlaps, and the last cut.
    masks = [(1 << (B+1))-1] * S
    for y in range(S):
        for m in range(B+1):
            if abs(offset(y)-m) <= R:
                masks[y] &= ~(1 << m)
    counts = Counter()
    for i, j in product(range(S), repeat=2):
        both = masks[i] & masks[j]
        for other in masks:
            valid = both & other
            assert valid
            counts[(valid & -valid).bit_length()-1] += 1
    assert counts[B] > 0 and pick([A+R+i*(2*R+1) for i in range(K)]) == B
    for _ in range(500):
        names = [rng.randrange(len(original)) for _ in range(K)]
        ys = [position[v//8] for v in names]
        m = pick(ys)
        assert pick([switch(m, y) for y in ys]) == m

    # Negative controls. A visible changed join and moving a single column
    # independently both change named balls in this same family.
    same_labels = graph(labels, colors, True)
    v = 8*labels[0][A-1]+2
    assert old[v] != ball(same_labels, v)
    partial = labels.copy()
    partial[0] = paired(labels, B)[0]
    one_column = graph(partial, colors, True)
    witness = 8*labels[0][A]+1
    assert abs(offset(A)-B) > R and old[witness] != ball(one_column, witness)
    print("Triples, needing last cut", sum(counts.values()), counts[B])
    print("Induced comparisons, with a boundary edge", used, boundary)
    print("Inverse choices 500, negative controls 2")


if __name__ == "__main__":
    check()
