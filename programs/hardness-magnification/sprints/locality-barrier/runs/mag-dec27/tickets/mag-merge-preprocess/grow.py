"""Finite controls for the mask and product argument in growth.md."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, log, log2, sqrt
from random import Random


def subsets(g, k):
    return [sum(1 << i for i in ix) for ix in combinations(range(g), k)]


def nearest():
    count = 0
    for b in (1, 2):
        half = subsets(2*b, b)
        for family in range(1, 1 << len(half)):
            P = [x for i, x in enumerate(half) if family >> i & 1]
            space = 1 << (2*b)
            d = [min((a ^ x).bit_count() for x in P) for a in range(space)]
            assert (sum(d)/space)**2 <= b*log(space/len(P))
            for x in range(space):
                for j in range(2*b):
                    assert abs(d[x] - d[x ^ (1 << j)]) <= 1
            count += 1
    print("half-set families", count)


def words(bits):
    while True:
        yield bits
        if not bits:
            break
        bits = (bits-1) & bits


def splice():
    g, b, pairs = 6, 2, 2
    all_bits = (1 << g) - 1
    rng = Random(238012)
    tally = Counter()
    for trial in range(24):
        V = rng.sample(subsets(g, 2*b), pairs)
        us = [[u for u in subsets(g, b) if u & v == u] for v in V]
        # One gate per orientation per pair. Feedback from the previous
        # two answers into the raw reader, plus fixed bits outside the support.
        gates = [rng.getrandbits(1 << (g+2)) for i in range(2*pairs)]
        if trial % 3 == 0:
            gates = [0] * (2*pairs)

        def transcript(row):
            state = 0
            for j, w in enumerate(row):
                t = ((state & 3) << g) | w
                state = 2*state + ((gates[j] >> t) & 1)
            return state

        colors = defaultdict(list)
        for U in product(*us):
            cells = defaultdict(list)
            points = [rng.getrandbits(g) & ~u for u in U]
            ranges = [[f | w for w in words(u)] for f, u in zip(points, U)]
            for w in product(*ranges):
                cells[transcript([a for x in w for a in (x, x)])].append(w)
            sig, entries = max(cells.items(), key=lambda kv: len(kv[1]))
            P = [set(e[i] for e in entries) for i in range(pairs)]
            losses = tuple(b-(len(p).bit_length()-1) for p in P)
            assert sum(losses) <= 2*pairs+pairs
            colors[sig, losses].append((U, P))
            tally["children"] += 1
        (sig, losses), family = max(colors.items(), key=lambda kv: len(kv[1]))
        alpha = [len(set(U[i] for U, _ in family))/comb(2*b, b) for i in range(pairs)]
        assert sum(log2(1/a) for a in alpha) <= pairs*(2+log2(b+1))
        ds = []
        for mask in range(1 << g):
            D = 0
            choices = []
            merged = []
            for i in range(pairs):
                kept = err = 0
                for part in (mask, all_bits ^ mask):
                    U, P = min(family, key=lambda item: (item[0][i] ^ (V[i] & part)).bit_count())
                    choices.append(P[i])
                    kept |= U[i] & part
                    err += (U[i] ^ (V[i] & part)).bit_count()
                D += err
                assert kept.bit_count() >= 2*b-err
                joint = {(x & mask) | (y & ~mask) for x, y in product(*choices[-2:])}
                assert all((any_flip ^ min(joint)) & ~kept == 0 for any_flip in joint)
                selected = min(subsets(g, 3), key=lambda s: (-(s & kept).bit_count(),
                                                              (s & ~V[i]).bit_count()))
                assert selected & ~V[i] == 0
                fiber = Counter(x & ~selected for x in joint)
                assert log2(max(fiber.values())) >= 3-2*losses[i]-err
                merged.append(joint)
                tally["support checks"] += 1
            ds.append(D)
            for row in product(*choices):
                assert transcript(row) == sig
                for i, (a, c) in enumerate(zip(row[::2], row[1::2])):
                    assert (a & mask) | (c & ~mask) in merged[i]
                tally["mixed rows"] += 1
        assert sum(ds)/len(ds) <= 2*sum(sqrt(b*log((2*b+1)/a)) for a in alpha)
        tally["masks"] += len(ds)
    print("product and selector", dict(tally))


def guards():
    cases = 0
    # Every single AND/OR reader that must transmit the flip forces
    # its other operand neutral, for every assignment to earlier inputs.
    for w in range(3, 7):
        for special in range(1 << w):
            for i, j in combinations(range(w), 2):
                other = 1 << j
                for a in range(1 << w):
                    if (a ^ special) & other:
                        b = a ^ (1 << i)
                        assert b != special
                        assert (a.bit_count() ^ b.bit_count()) & 1
                        for f in (int.__and__, int.__or__):
                            for x in (0, 1):
                                if f(0, x) != f(1, x):
                                    assert (f(0, x), f(1, x)) == (0, 1)
                        cases += 1
    print("guard flips", cases)


if __name__ == "__main__":
    nearest()
    splice()
    guards()
