"""Finite checks of the campaign of promotions and the equal-rank sign bound."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb
from random import Random


def profile(blocks, n):
    near = [set() for _ in range(n)]
    colours = Counter()
    used = set()
    counts = [0, 0, 0]
    for piece in blocks:
        assert not used.intersection(piece)
        used.update(piece)
        counts[len(piece)-1] += 1
        for x, y in zip(piece, piece[1:]):
            near[x].add(y)
            near[y].add(x)
        # The two nontrivial palettes are parity of the edge sum
        # and parity of the middle label. Isolates have one colour.
        if len(piece) == 2:
            colours[2, sum(piece) % 2] += 1
        if len(piece) == 3:
            colours[3, piece[1] % 2] += 1
    assert len(used) == n
    return tuple(counts), colours, near


def promotion(t):
    _, c, a = t
    return (c+a) % 2, c % 2


def replay():
    rng = Random(39)
    z = 9
    M = 2**z
    n = 6*M + 3*z + 3
    labels = rng.sample(range(n), n)
    isolates = [(labels.pop(),) for _ in range(M+z-1)]
    edges = [(labels.pop(), labels.pop()) for _ in range(M+z+2)]
    triples = [(labels.pop(), labels.pop(), labels.pop()) for _ in range(M)]
    assert not labels
    a, weights, _ = profile(isolates + edges + triples, n)
    assert a == (M+z-1, M+z+2, M)
    (x, y), left, right = [edges.pop() for _ in range(3)]
    bridge = (x+y) % 2
    reserves = []
    indices = defaultdict(list)
    for i, j in zip(isolates, edges):
        colour = promotion(i+j)
        if len(indices[colour]) < 2:
            indices[colour].append(len(reserves))
            reserves.append((i, j))
    assert len(reserves) == z-1
    for i, j in reserves:
        isolates.remove(i)
        edges.remove(j)
    fixed = isolates + edges
    upper = fixed + triples + [(x,)+left, (y,)+right] + [i+j for i, j in reserves]
    b, _, target = profile(upper, n)
    assert b == (M, M, M+z+1)
    trials = []
    for k in range(0, M, 2):
        u, c, a1 = triples[k]
        v, d, e = triples[k+1]
        if (u+v) % 2 != bridge:
            continue
        i = indices[promotion(triples[k])][0]
        j = indices[promotion(triples[k+1])][-1]
        assert i != j
        lower = fixed + triples[:k] + triples[k+2:]
        lower += [(u, v), (c, a1), (d, e), (x,), (y,), left, right]
        for pos, (single, pair) in enumerate(reserves):
            lower += [single+pair] if pos in (i, j) else [single, pair]
        sizes, value, source = profile(lower, n)
        assert (sizes, value) == (a, weights)
        assert all(source[l] <= target[l] for l in range(n) if l not in (u, v))
        assert source[u] == {v} and source[v] == {u}
        assert target[u] == {c} and target[v] == {d}
        trials.append((u, c, v, d))
    # All the following vertex orders use the very same upper labelling.
    # Extending the singleton ranks by maximum makes them monotone.
    distinct = set()
    for case in range(500):
        def rank(i, j):
            return ((i+1)*(j+3)*(case+1) + j*j + 17*case*j) % 4001, j
        hits = [p for p, (u, c, v, d) in enumerate(trials)
                if rank(u, v) <= rank(u, c) and rank(v, u) <= rank(v, d)]
        assert hits
        distinct.add(hits[0])
    assert len(distinct) > 1
    return n, len(trials), 500, len(distinct)


def atom_check():
    directions = [(1, 0), (0, 1), (1, 1), (-1, 1)]
    batches = list(combinations(directions, 2))
    cases = 0
    for ell in (2, 4):
        for selected in product(batches, repeat=ell):
            counts = Counter({(0, 0): 1})
            for batch in selected:
                for x, y in batch:
                    updated = Counter()
                    for (u, v), multiplicity in counts.items():
                        for s in (-1, 1):
                            updated[u+s*x, v+s*y] += multiplicity
                    counts = updated
            assert max(counts.values()) <= comb(ell, ell//2)**2
            cases += 1
    return cases


if __name__ == "__main__":
    print("order, lower witnesses, score systems, distinct first hits", replay())
    print("rank-two sign comparisons", atom_check())
