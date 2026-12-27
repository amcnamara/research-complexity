"""Finite adversarial checks for split.md. Standard library, exact binary arithmetic."""
from collections import Counter
from functools import reduce
from itertools import combinations
from operator import xor
from random import Random


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def span(vectors):
    values = {0}
    for v in vectors:
        if v not in values:
            values |= {x ^ v for x in values}
    return values


def dim(space):
    k = len(space).bit_length() - 1
    assert 1 << k == len(space) and 0 in space
    return k


def subsets(mask, k):
    for chosen in combinations(bits(mask), k):
        yield sum(chosen)


def marked(active, space, first, erased):
    for M in subsets(active, dim(space)):
        if len({z & M for z in space}) != len(space):
            continue
        if len(span([*erased, *(first[h] for h in bits(M))])) == len(space) * len(erased):
            return M
    return None


def lift(whole, block, erased):
    """Make a linear map zero on erased, recovering block vectors up to intersection."""
    pi = dict.fromkeys(erased, 0)
    for group in (block, whole ^ block):
        for e in bits(group):
            if e not in pi:
                pi.update({x ^ e: v ^ (e & block) for x, v in pi.items()})
    assert all((pi[x] ^ x) in erased for x in span(bits(block)))
    return pi


def decompose(graph, blocks, p, initial, counts):
    first = {1 << i: a for i, a in enumerate(p)}
    edges = sum(first)
    vertices = sorted(set().union(*map(set, graph)))
    stars = [sum(1 << i for i, e in enumerate(graph) if w in e) for w in vertices]
    full = sum(blocks)
    assert full == reduce(int.__or__, blocks)
    response = [reduce(xor, (first[h] for h in bits(q)), 0) for q in range(edges + 1)]
    # Instance of (1) with all admissible tests, including arbitrary errors from initial.
    A = sum(h for h in first if first[h] not in initial)
    T, V, M = set(initial), {0}, 0
    additions = losses = repairs = debt = discarded = 0
    for block in blocks:
        left = span(bits(block))
        lifts = {err ^ a: a for err in sorted(initial) for a in sorted(left)}
        tests = [(q, [lifts[response[q & s]] for s in stars]) for q in range(edges + 1)
                 if all(response[q & s] in lifts for s in stars)]
        old_A, old_T, old_V = A, T, V
        debt += dim(T & left)
        chosen = []
        add = None
        while True:
            before_A, before_T, before_V, before_M = A, T, V, M
            if add is None:
                T = span([*T, *bits(block)])
                A = sum(h for h in first if first[h] not in T)
                V = {z & A for z in V}
            else:
                assert (add & A) not in V
                V = V | {z ^ (add & A) for z in V}
                chosen.append(add)
            assert all(response[s & z] in T for s in stars for z in V)
            spent = 0
            while (M := marked(A, V, first, T)) is None:
                S = A
                while S:
                    larger = span([*T, *(first[h] for h in bits(S))])
                    j = dim(larger) - dim(T)
                    supported = {z for z in V if not z & ~S}
                    if dim(supported) > j:
                        break
                    S = (S - 1) & A
                assert S and j
                spent += j
                T = larger
                A = sum(h for h in first if first[h] not in T)
                V = {z & A for z in V}
                counts["repair operations"] += 1
            gone = before_A ^ A
            assert gone & discarded == 0 and gone & A == 0
            discarded |= gone
            lost = {z for z in before_V if z & A == 0}
            # Select the restricted mark set inside the old marking.
            assert marked(before_M & gone, lost, first, before_T) is not None
            assert all(response[z & s] in before_T for s in stars for z in lost)
            saved = dim(V) + dim(lost) - dim(before_V)
            assert 0 <= saved <= int(add is not None) <= saved + dim(lost)
            assert spent <= dim(lost)
            if add is not None and not saved:
                counts["vanished additions"] += 1
            losses += dim(lost)
            repairs += spent
            add = next((q for q, _ in tests if q & A not in V), None)
            if add is None:
                break
        U = old_A ^ A
        additions += len(chosen)
        pi = lift(full, block, old_T)
        # Representatives of each surviving test, using old vectors and *whole* generators.
        rep = {(z & A): (z, 0) for z in old_V}
        for q in chosen:
            rep.update({k ^ (q & A): (z, g ^ q) for k, (z, g) in rep.items()})
        for q, labels in tests:
            z, g = rep[q & A]
            r = q ^ z ^ g
            counts["whole tests"] += 1
            for s, f in zip(stars, labels):
                assert f ^ response[s & q] in initial
                edge = pi[response[s & r & U]]
                cost = f ^ pi[f]
                shared = pi[response[g & s]]
                assert cost in old_T & left
                assert f == edge ^ cost ^ shared
                counts["recovered stars"] += 1
                counts["nonzero generator contributions"] += bool(shared)
                counts["nonzero repaired contributions"] += bool(cost)
    assert dim(T) == full.bit_count() and not A
    assert debt == dim(initial) + repairs
    assert repairs <= losses and additions <= 2 * losses
    counts["instances"] += 1


def main():
    counts = Counter()
    theta = [(i, j) for i in range(2) for j in range(2, 5)]
    # Two independent cycles get the same first factor after removing block 1.
    # A repair consumes one dimension mixing BOTH future blocks.
    decompose(theta, [1, 2, 4], [7, 6, 6, 6, 6, 6], {0}, counts)
    assert counts["vanished additions"] == counts["repair operations"] == 1
    print("mixed repair", dict(counts))
    for pattern in range(1 << len(theta)):
        p = [6 | (pattern >> e & 1) for e in range(len(theta))]
        for blocks in ([1, 2, 4], [2, 4, 1]):
            for erased in ({0}, {0, 3}):
                decompose(theta, blocks, p, erased, counts)
    rng = Random(27122026)
    graph = theta + [(2, 3), (3, 4)]
    for _ in range(240):
        blocks = [3, 12, 48]
        rng.shuffle(blocks)
        p = [rng.randrange(64) for _ in graph]
        erased = span(rng.randrange(64) for _ in range(rng.randrange(4)))
        decompose(graph, blocks, p, erased, counts)
    print("all cases", dict(counts))


if __name__ == "__main__":
    main()
