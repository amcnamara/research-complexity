"""Finite controls for the released links, logical probe and auxiliary pins."""
from itertools import combinations, product


def submasks(x):
    y = x
    while y:
        yield y
        y = (y - 1) & x
    yield 0


def fibers():
    free = full = retargeted = 0
    for q in (2, 3):
        # Two possible symbols on either cycle coordinate, q on the link.
        width = 4 * q
        odd = {j for j in range(1 << q) if j.bit_count() % 2}
        even = set(range(1 << q)) - odd
        margins = []
        for x in range(1 << width):
            a = b = c = 0
            for i in range(width):
                if x & (1 << i):
                    a ^= 1 << (i // (2 * q))
                    b ^= 1 << ((i // q) % 2)
                    c ^= 1 << (i % q)
            margins.append((a, b, c))
        for perm in range(1 << width):
            # Every supported coefficient mask, with no imposed target.
            sets = {}
            for x in submasks(perm):
                a, b, c = margins[x]
                sets.setdefault((a, b), set()).add(c)
            released = sets[0, 0] == even
            repeated = any(((perm >> (i * q)) & ((1 << q) - 1)) ==
                           (1 << q) - 1 for i in range(4))
            assert not repeated or released
            full += repeated
            free += released
            if released:
                for (a, b), possible in sets.items():
                    if a.bit_count() % 2:
                        assert b.bit_count() % 2 and possible == odd
                        retargeted += len(odd)
    return free, full, retargeted


def rings():
    # Every affine relation on a pair of binary symbols.
    pairs = list(product(range(2), repeat=2))
    relations = [frozenset(xs) for n in (0, 1, 2, 4) for xs in combinations(pairs, n)]
    local_ok = routed = unresolved = 0
    for lists in product(relations, repeat=3):
        # Edge i joins the second coordinate of i to the first of i+1.
        local = True
        hard = 0
        for i, left in enumerate(lists):
            right = lists[(i+1) % 3]
            local &= any(y == z for _, y in left for z, _ in right)
            free = (all((x, 1-y) in left for x, y in left) or
                    all((1-z, w) in right for z, w in right))
            hard += not free
        solved = any(all((row[i-1], row[i]) in lists[i] for i in range(3))
                     for row in product(range(2), repeat=3))
        # All pairs but no triple in the catalogue.
        assert not solved or local
        if local:
            local_ok += 1
            if hard <= 1:
                assert solved
                routed += 1
            elif not solved:
                unresolved += 1
    assert unresolved > 0
    return len(relations) ** 3, local_ok, routed, unresolved


def probes():
    checks = 0
    equal = {(0, 0), (1, 1)}
    broken = {(1, 0), (0, 1)}
    repair = broken | {(0, 0)}
    # The odd combination of the three gives (1,1).
    filled = repair | {tuple(sum(x[j] for x in repair) % 2 for j in (0, 1))}
    assert len(filled) == 4
    for n in range(3, 10):
        full = (1 << n) - 1
        for active, allowed in [(True, filled), (False, broken)]:
            covered = set()
            for row in product(range(2), repeat=n):
                accepted = sum(1 << i for i in range(n)
                               if (row[i-1], row[i]) in (equal if i else allowed))
                covered.update(submasks(accepted))
            assert covered == set(range(full + int(active)))
            checks += len(covered)
    return checks


def batches():
    trials = crossing = 0
    for extra, w, b, residue in product(range(8), range(1, 43), (1, 2, 9), range(43)):
        if residue >= w:
            continue
        # extra independently variable binary coordinates of odd vectors.
        q = 1 + 2 * (1 << extra)
        d = (q + 7) // 8
        H = w * (8*d + 1) + residue
        T = 8*d + 17
        pin = b * ((H - 8*d) // w) + T - 2*d
        negative = b * ((H - q) // w) + T - 1
        assert pin < negative <= b * (H // w) + T
        # Any nonempty set of missing hard bits includes one paid batch.
        for more in range(4):
            p = b * ((H - 8*d - more) // w) + T - 2*d - more
            assert p <= pin
        trials += 1
        crossing += H // w != (H - 8*d) // w
    return trials, crossing


if __name__ == "__main__":
    for test in (fibers, rings, probes, batches):
        print(test.__name__, test())
