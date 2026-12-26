"""Check the raw placement argument on an ordered two-stage tree."""

from collections import Counter
from itertools import combinations, permutations
from math import comb, log2


def entropy(counts):
    total = sum(counts.values())
    return sum((v/total)*log2(total/v) for v in counts.values())


def run():
    v = 6
    pairs = list(combinations(range(v), 2))
    q = len(pairs)
    mask = (1 << q)-1
    yes = [sum(1 << pairs.index(e) for e in combinations(c, 2))
           for c in combinations(range(v), 3)]
    layer = [sum(1 << j for j in c) for c in combinations(range(q), 3)]
    no = [x for x in layer if x not in yes]

    def clique(x):
        return any(x & y == y for y in yes)

    assert all(clique(y) for y in yes)
    assert all(not clique(z) for z in no)
    # Unlabelled bundles. Omit one edge and duplicate another.
    def pack(x):
        return (x & ~1) | ((x >> 1) & 1)

    assert len({pack(x) for x in layer}) == comb(q, 3)
    positives = {pack(x) for x in yes}
    for p in permutations(range(v)):
        trans = [1 << pairs.index(tuple(sorted((p[i], p[j])))) for i, j in pairs]
        assert positives == {pack(sum(trans[j] for j in range(q) if x >> j & 1))
                             for x in yes}

    # The first position can be copied again exactly in this safe case.
    def share(z):
        return not z & 1 and not clique(z | 1)

    def second(z, x):
        if share(z):
            return z | (x & 1) | ((x ^ (x & 1)) << q) | (1 << (2*q))
        return z | (x << q) | (1 << (2*q+1))

    def host(w):
        a = w & mask
        b = (w >> q) & mask
        mode = w >> (2*q)
        return (clique(a) or (mode == 1 and clique(b | (a & 1)))
                or (mode == 2 and clique(b)))

    schedule, accepts, rejects = Counter(), Counter(), Counter()
    sent = set()
    for j, z in enumerate(no):
        tag = share(z)
        schedule[tag] += 1
        for y in yes:
            a = second(z, y)
            assert host(a) and z & a == z and a.bit_count() == 7
            accepts[a] += 1
        # Fix the tree before all no choices. The second yes may use z.
        index = j % len(yes)
        a = second(z, yes[index])
        rises = a ^ z
        assert rises.bit_count() == 4
        for w in no:
            b = second(z, w)
            assert not host(b) and b.bit_count() == 7
            rejects[b] += 1
            packet = (b, tag, index, rises)
            # Given the packet, replace just the active positions by yes.
            active = ((mask ^ 1) << q) | 1 if tag else (mask << q)
            bits = (yes[index] << q) & active
            rebuilt = (b & ~active) | bits | ((yes[index] & 1) if tag else 0)
            assert rebuilt == a and rebuilt & ~rises == z
            assert packet not in sent
            sent.add(packet)
    assert len(sent) == len(no)**2
    gap = log2(len(no)/len(yes))
    # Here both images reveal the tag, and the data on the constant wires.
    assert abs(entropy(rejects)-entropy(accepts)-gap) < 1e-8
    print("vertex relabellings 720, layer", len(layer))
    print("schedules", dict(schedule), "trajectories", len(sent))
    print("single-stage entropy difference", round(gap, 6), "bits")


if __name__ == "__main__":
    run()
