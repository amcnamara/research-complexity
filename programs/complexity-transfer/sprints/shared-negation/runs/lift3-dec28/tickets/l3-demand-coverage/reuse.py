"""Slot events through different permutations. All bits are abstract clocks."""
from itertools import combinations, permutations, product


def event_checks():
    total = tight = 0
    for n in range(1, 7):
        words = range(1 << n)
        for size in range(1, n+1):
            for cuts in combinations(range(1, n+1), size):
                # Vary a residue slot and a sparse union of slots.
                for slots in product(range(3), repeat=size):
                    hits = 0
                    for word in words:
                        accepted = True
                        for slot, cut in zip(slots, cuts):
                            seen = (word % (1 << cut)).bit_count()
                            if (seen % 2 != slot if slot < 2 else seen % 5 not in (0, 2)):
                                accepted = False
                                break
                        hits += accepted
                    assert hits << size <= 1 << n
                    tight += hits << size == 1 << n
                    total += 1
    return total, tight


def scans():
    # A physical wire occurring at three cuts of every permutation.
    # A clock word activating it must satisfy all occurrences at once.
    candidates = set(range(64))
    tested = 0
    for order in permutations(range(6)):
        live = set()
        for word in range(64):
            seen = 0
            for j, i in enumerate(order):
                seen += (word >> i) & 1
                if j % 2 and seen % 2:
                    break
            else:
                live.add(word)
        assert len(live) == 8
        candidates &= live
        tested += 1
    assert candidates == {0, 63}
    return tested, len(candidates)


if __name__ == "__main__":
    print("slot constraints, tight", event_checks())
    print("orders, common words", scans())
