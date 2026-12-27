"""Perfect or partial matchings and one-pass replay for toy sparse sets."""
from collections import Counter
from itertools import combinations
from math import prod
from random import Random


def pairings(items):
    if not items:
        yield ()
        return
    for i in range(1, len(items)):
        for rest in pairings(items[1:i] + items[i+1:]):
            yield ((items[0], items[i]),) + rest


def probability():
    cases = 0
    for n in range(2, 11, 2):
        total = prod(range(n - 1, 0, -2))
        hits = Counter()
        for matching in pairings(tuple(range(n))):
            unions = [0]
            for a, b in matching:
                unions += [x | 1 << a | 1 << b for x in unions]
            hits.update(unions)
        for mask in range(1 << n):
            t = mask.bit_count()
            h = min(t, n-t)
            assert hits[mask] == hits[mask ^ ((1 << n) - 1)]
            if h % 2:
                assert not hits[mask]
            else:
                pairs = h//2
                assert hits[mask] * prod(range(n-1, n-h, -2)) == total * prod(range(h-1, 0, -2))
                assert hits[mask] * n**pairs <= total * h**pairs
            cases += 1
    print("exact matching events", cases)


def allocate(edges, block_size, used=frozenset()):
    if not edges:
        return {}
    i, j = edges[0]
    for v in (i, j):
        for slot in ((v//block_size, 0), (v//block_size, 1)):
            if slot not in used:
                rest = allocate(edges[1:], block_size, used | {slot})
                if rest is not None:
                    rest[slot] = (v, (1 << i) | (1 << j))
                    return rest
    return None


def check(edges, totals, catalogue=False):
    size, blocks, k = 3, 4, 2
    n = size*blocks
    paired = sum((1 << i) | (1 << j) for i, j in edges)
    points = [i for i in range(n) if paired >> i & 1]
    other = [i for i in range(n) if not (paired >> i & 1)]
    sample = sum(1 << i for i in points[:2*k+1])
    assert sample.bit_count() == 2*k+1
    plans = {}
    for length in range(k+1):
        for names in combinations(range(blocks), length):
            inside = [e for e in edges if all(p//size in names for p in e)]
            plans[names] = allocate(inside, size)
            assert plans[names] is not None and len(plans[names]) == len(inside)
            totals["lists"] += 1
    if any(i//size == j//size for i, j in edges):
        totals["loop cases"] += 1

    if catalogue:
        # The whole first block is uncovered, plus one bit in the last.
        # The first three live words are 000, 001 and 010.
        assert other == [0, 1, 2, 11]
        assert size == 3

    def compress(x):
        value = 0
        for i, j in edges:
            value = 2*value + (((x >> i) ^ (x >> j)) & 1)
        if catalogue:
            return 8*value + 4*(x >> 11) + min(3, x & 7)
        for i in other:
            value = 2*value + ((x >> i) & 1)
        return value

    # In each of four distinct valid fibers allow an arbitrary orientation,
    # with a possible change on one particular edge. Verify membership
    # of the entire compressed word even if its short label looks valid.
    reps = {}
    yes = set()
    for x in range(1 << n):
        code = compress(x)
        if (code % 2 and not catalogue) or code in reps or (catalogue and x & 7 >= 3):
            continue
        i, j = edges[len(reps) % len(edges)]
        reps[code] = x
        for y in (x, x ^ paired):
            yes.update([y, y ^ (1 << i) ^ (1 << j)])
        if len(reps) == 4:
            break
    assert len(yes) == 16
    for x, y in combinations(yes, 2):
        if compress(x) == compress(y):
            assert min((x ^ y).bit_count(), (x ^ paired ^ y).bit_count()) <= k
    for x in range(1 << n):
        code = compress(x)
        valid = code in reps
        provisional = False
        identifier = code - 1 if catalogue and code % 4 == 3 else (code if catalogue else code & ~1)
        if identifier in reps:
            y = reps[identifier]
            if valid:
                assert (x ^ y) & ~paired == 0
            flip = ((x ^ y) & sample).bit_count() > k
            ref = y ^ (paired if flip else 0)
            diff = x ^ ref
            if x in yes:
                assert diff.bit_count() <= k
                totals["positive flips"] += flip
            names = tuple(i for i in range(blocks) if (diff >> (size*i)) & 7)
            if len(names) <= k:
                guesses = ref
                for (owner, _), (pin, mask) in plans[names].items():
                    assert pin//size == owner
                    if diff >> pin & 1:
                        guesses ^= mask
                if valid:
                    assert guesses == x
                    totals["verified replays"] += 1
                provisional = guesses in yes
            else:
                assert x not in yes
        assert (valid and provisional) == (x in yes)
        totals["false accepts without guard"] += provisional and not valid
        totals["inputs"] += 1


if __name__ == "__main__":
    probability()
    rng = Random(7308)
    tallies = Counter()
    for number in range(3, 7):
        for _ in range(8):
            positions = rng.sample(range(12), 2*number)
            check(list(zip(positions[::2], positions[1::2])), tallies)
    assert tallies["false accepts without guard"] > 0
    print("one-pass checks", dict(tallies))
    whole = Counter()
    for _ in range(8):
        positions = rng.sample(range(3, 11), 8)
        check(list(zip(positions[::2], positions[1::2])), whole, catalogue=True)
    print("whole block checks", dict(whole))
