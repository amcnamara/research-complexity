"""Finite completion checks for adaptive threshold reservations.

Four ordered slots, one visible raw bit in each, and a second row per slot
that none of the high queries touches. A successful slot has a one in
either row. These toy predicates allow both signs of a query.
"""
from itertools import combinations, product
from collections import Counter


pairs = list(combinations(range(4), 2))
tests = [(pair, mask) for pair in pairs for mask in range(16)]
worlds = range(16)  # visible rows. The unused rows start at zero.


def hit(q, w):
    (a, b), mask = q
    return (mask >> (2*((w >> a) & 1) + ((w >> b) & 1))) & 1


def first(sequence, w):
    return next((i for i, q in enumerate(sequence) if hit(q, w)), len(sequence))


def play(family, counts):
    active = [0, 1, 2, 3]
    free = set(worlds)
    decisions = []
    saved = []
    for sequence in family:
        lo, hi = 0, len(sequence)
        while lo < hi:
            mid = (lo+hi+1)//2
            left, right = active[:len(active)//2], active[len(active)//2:]
            assert left and right
            leftmask = sum(1 << i for i in left)
            rightmask = sum(1 << i for i in right)
            candidates = [w for w in free if not w & leftmask and first(sequence, w) < mid]
            if candidates:
                witness = min(candidates)
                path = sequence[first(sequence, witness)][0]
                locked = rightmask | sum(1 << i for i in path)
                free = {w for w in free if not (w ^ witness) & locked}
                active = left
                hi = mid-1
                counts['yes'] += 1
                counts['uses right success'] += bool(witness & rightmask)
                saved.append((path, witness))
            else:
                free = {w for w in free if not w & leftmask}
                active = right
                lo = mid
                counts['no'] += 1
            decisions.append((sequence, mid, bool(candidates)))
            assert free and any(w % (1 << (active[-1]+1)) == 0 for w in free)
            assert all((first(seq, w) < j) == answer for seq, j, answer in decisions
                       for w in free)
            assert all((w ^ witness) & (1 << i) == 0
                       for path, witness in saved for i in path for w in free)
        assert all(first(sequence, w) == lo for w in free)
    assert len(active) == 1
    slot = active[0]
    base = min(w for w in free if not w % (1 << (slot+1)))
    # Change the unused row in the slot to a success. The first failure time
    # moves to the slot itself. All visible high prefix replies still agree.
    changed = base | (1 << (slot+4))
    def error(w):
        return any(w & (17 << i) for i in range(slot+1))
    assert not error(base) and error(changed)
    assert all(first(seq, w) == first(seq, changed) for seq in family for w in free)
    counts['survivors'] += 1
    counts['later already bad'] += bool(base)


def rule():
    counts = Counter()
    for a, b in product(tests, repeat=2):
        play([[a], [b]], counts)
    for f, g, h in product(range(16), repeat=3):
        play([[((0, 1), f), ((2, 3), g), ((0, 3), h)]], counts)
    # A negative under an all-negative restriction does not survive when
    # one instead permits the right half to vary. Bit 2 alone witnesses it.
    q = ((1, 2), 0b1010)
    assert not hit(q, 0) and hit(q, 4)
    assert all(counts[k] for k in ['yes', 'no', 'uses right success', 'later already bad'])
    print("adaptive cases", dict(counts))


def probes():
    # Toy path certificates over the surviving row. If each row has three
    # private components, success can be planted at one of many triples.
    # Enumerate every signed pair of probes consistent on a negative world.
    # Fix one such path for every positive, as in the small test phase.
    goods = [sum(1 << (3*i+j) for j in range(3)) for i in range(7)]
    def negative(w):
        return not any(w & g == g for g in goods)
    def agree(w, path):
        return all(((w >> pos) & 1) == bit for pos, bit in path)
    cases = 0
    for positions in combinations(range(21), 2):
        for signs in product(range(2), repeat=2):
            path = tuple(zip(positions, signs))
            base = sum(bit << pos for pos, bit in path)
            assert negative(base) and agree(base, path)
            for seen in combinations(range(7), 2):
                g = next(g for i, g in enumerate(goods)
                         if i not in seen and all(not (g >> pos) & 1 for pos in positions))
                changed = base | g
                assert agree(changed, path) and not negative(changed)
                assert all((base & goods[i]) == (changed & goods[i]) for i in seen)
                cases += 1
    print("protected signed paths and observed rows", cases)


if __name__ == "__main__":
    rule()
    probes()
