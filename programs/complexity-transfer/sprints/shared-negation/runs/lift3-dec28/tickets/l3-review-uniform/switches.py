"""Exercise the conditional switch interface with and without a damaged local scan."""
from collections import Counter
from itertools import product


H, S = 6, 32
V = set(range(2**H))
FAULT = {0}
TAIL = (2, 21)
LIST = {v: [(v + 17*i) % len(V) for i in range(9)] for v in V}
ROWS = range(4)
FIELDS = range(5)  # count, rank, presence, two signed coordinates
BOTH = frozenset((0, 1))
EMPTY = frozenset()


def address(v, row):
    # Four injectively named pairs, using vertex-dependent permutations.
    return ((row * (1 + 2*(v % 2))) ^ (v >> 1)) % 4


def truth(row, x):
    return frozenset(((row & x).bit_count() % 2,))


def position(x, y, i):
    low = (1 << i)-1
    return (y & low) | (x & ~low)


def closure():
    bad = FAULT
    while True:
        blocked = FAULT | {v for v in V if sum(x in bad for x in LIST[v]) >= 5}
        loss = {y: {x for x in V if any(position(x, y, i) in blocked or
                                         (i, position(x, y, i)) == TAIL
                                         for i in range(H+1))} for y in V}
        new = {y for y in V if 4*len(loss[y]) >= S}
        assert bad <= new and 4*len(new) <= S
        if new == bad:
            assert all(len(bad | loss[y]) < S for y in V-bad)
            return bad, blocked, loss
        bad = new


BAD, BLOCKED, LOSS = closure()


def rebuild(exact, stale):
    good = set()
    split = 0
    for v, row in product(V-BLOCKED, ROWS):
        signs = (1, 1, 1, row % 2, row // 2)
        votes = Counter()
        cohorts = []
        for field in FIELDS:
            support = set()
            for i, x in enumerate(LIST[v]):
                # One exception sends silence, others give every flag.
                if x in BAD:
                    if x != 8:
                        for b in BOTH:
                            votes[field, b] += 1
                elif exact or (row < 3 and (i+2*field) % 9 < 7):
                    votes[field, signs[field]] += 1
                    support.add(x)
            cohorts.append(support)
        assert all(votes[f, 1-signs[f]] < 5 for f in FIELDS)
        complete = all(votes[f, signs[f]] >= 5 for f in FIELDS)
        if complete and len(set.intersection(*cohorts)) < 5:
            split += 1
        if complete and not (stale and v == 8):
            good.add((v, address(v, row)))
        assert not exact or complete
    if not exact:
        assert split
    return good


def trial(exact, stale=False, veto=False):
    common = rebuild(exact, stale)
    current = {}
    for x, row in product(V, ROWS):
        bits = truth(row, x)
        if x in BAD:
            bits = EMPTY if x == 8 else BOTH
        elif not exact and (x+row) % 5 == 0:
            bits = EMPTY
        current[x, address(x, row), x] = bits
    for level in range(H):
        outgoing = {}
        for v, row in product(V, ROWS):
            base = (v >> level) << level
            sources = range(base, base+(1 << level))
            key = address(v, row)
            active = (v, key) in common
            if veto:
                active &= all(current[v, key, x] for x in sources)
            for u in [v, v ^ (1 << level)]:
                # Model an injective change of address separately per input bit.
                for x in sources:
                    flags = current[v, key, x] if active else EMPTY
                    if v in BLOCKED or (level, v) == TAIL:
                        flags = BOTH
                    loc = u, address(u, row), x
                    assert loc not in outgoing
                    outgoing[loc] = flags
        current = outgoing
    silent = crossed = checked = 0
    for y, row in product(V-BAD, ROWS):
        for x in V-BAD-LOSS[y]:
            flags = current[y, address(y, row), x]
            assert flags <= truth(row, x)
            silent += not flags
            crossed += any(position(x, y, i) in BAD-BLOCKED for i in range(1, H))
            checked += 1
    assert crossed
    print('exact, stale, veto, checked, crossed, silent',
          exact, stale, veto, checked, crossed, silent)
    return silent


if __name__ == '__main__':
    assert trial(True) == 0
    assert trial(False) > 0
    assert trial(True, stale=True) > 0
    assert trial(True, veto=True) > 0
