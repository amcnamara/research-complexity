"""Small exact checks for the matching construction and random supersets."""

from itertools import combinations
from math import comb
from random import Random


def subsets(mask):
    cur = mask
    while True:
        yield cur
        if not cur:
            return
        cur = (cur - 1) & mask


def level(n, k):
    return [sum(1 << i for i in part) for part in combinations(range(n), k)]


def star(symbol, rhs):
    choices = (0, 1) if symbol == 2 else (symbol,)
    return {t for t in range(16)
            if all(((t & (14 | bit)).bit_count() % 2) == rhs
                   for bit in choices)}


def labels(ports):
    return {(s, b) for s in range(16) for b in (0, 1)
            if all((t & s).bit_count() % 2 == b for t in ports)}


def matching():
    # Two sides of order five. Offsets 0,1,2,3 are the four edges,
    # with offset zero reserved. Offsets 1 and 2 already span a cycle.
    count = 0
    n = 5
    all_bits = (1 << n) - 1
    masks = [1 << i for i in range(n)]
    for free in range(all_bits+1):
        d = free.bit_count()
        for fixed in subsets(all_bits ^ free):
            values = [2 if free & i else int(bool(fixed & i)) for i in masks]
            ports = [star(symbol, int(u == 0)) for u, symbol in enumerate(values*2)]
            tables = [labels(p) for p in ports]
            for u, table in enumerate(tables):
                assert all((s & 14) in (0, 14) for s, _ in table)
                assert all(b == ((s >> 1) & int(u == 0)) for s, b in table)
                assert len(ports[u]) in (4, 8)
            # By connectivity the only possible primary multipliers are
            # the two common bits. Check all remaining matching choices.
            odd = set()
            for base in (0, 14):
                for z in range(1 << n):
                    parities = [{b for s, b in table if s == (base | (z >> (u % n) & 1))}
                                for u, table in enumerate(tables)]
                    if all(parities) and sum(1 in bs for bs in parities) % 2:
                        odd.add((base, z))
            assert odd == {(14, fixed | w) for w in subsets(free)}
            signals = [any(t & 1 for t in p) for p in ports[:n]]
            flip = [sum(signals) - x >= n-d for x in signals]
            for u, orig in enumerate(ports):
                enlarged = orig | {t ^ 1 for t in orig} if flip[u % n] else orig
                assert enlarged == star(fixed >> (u % n) & 1, int(u == 0))
            count += 1
    print("matching words", count)


def compare():
    # A trigger reads one observed position of the face and two labels.
    # Fixed observations use distinct values for zero and one, both
    # disappearing when the corresponding position is made free.
    n, d, r = 7, 2, 4
    rng = Random(3718)
    scope = (1 << n)-1
    small = level(n, d)
    big = level(n, r)
    count = won = captured = 0
    for _ in range(32):
        patterns = []
        for _ in range(9):
            port = rng.choice(level(n, 1))
            mask = rng.choice(level(n, 2))
            patterns.append((port, rng.randrange(2)*port, mask, rng.randrange(128) & mask))

        def passes(z, free):
            return not any(not (port & free) and port & z == match and z & mask == skip
                           for port, match, mask, skip in patterns)

        for h in (0, 1):
            j = d - h
            successes = 0
            for free in small:
                for base in subsets(scope ^ free):
                    values = [base | part for part in subsets(free) if passes(base | part, free)]
                    count += 1
                    successes += int(1 <= len(values) <= (1 << h))
            won += successes
            sensitive = 0
            for free in big:
                for base in subsets(scope ^ free):
                    values = {base | part for part in subsets(free) if passes(base | part, free)}
                    weight = 0
                    for point in values:
                        flips = sum(i for i in level(n, 1) if i & free and point ^ i not in values)
                        weight += 2 ** (flips.bit_count()/2)
                        sensitive += sum(1 for mark in small if mark & free == mark
                                         and (flips & mark).bit_count() >= j)
                    assert weight <= 2**r + 1e-9
            # Count triples (marked face, point, larger free set) without
            # asymptotic estimates. At least one point and this many larger
            # sets must work per success, since at most j positions matter.
            assert sensitive >= successes * comb(n - d - j, r - d)
            captured += sensitive
    print("filter and face checks", count, "successful", won, "sensitive triples", captured)


if __name__ == "__main__":
    matching()
    compare()
