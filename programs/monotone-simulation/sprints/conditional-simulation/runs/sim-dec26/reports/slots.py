"""Small exact controls for the masked projection with replicated slots."""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction
from math import comb


def parts():
    # Explicitly audit each assignment to a selector tuple. A pair part
    # passes by one real slot or by a skip whose endpoint was not selected.
    total = 0
    for u in range(3, 7):
        k = (u+1)//2
        edges = list(combinations(range(u), 2))
        selections = list(combinations(range(u), k))
        masks = [sum(1 << i for i, e in enumerate(edges)
                     if set(e) <= set(S)) for S in selections]
        for word in range(1 << len(edges)):
            # The four real slots are indexed by the two choices on each side.
            slots = [int(bool(word & (1 << i))) << ((word+i) % 4)
                     for i in range(len(edges))]
            for S, required in zip(selections, masks):
                passes = all(a not in S or b not in S or slot
                             for (a, b), slot in zip(edges, slots))
                assert passes == (word & required == required)
                total += 1
    return total


def first_hits():
    # Conditional on the true lift. Aggregate over product masks exactly.
    checks = 0
    for n in range(1, 9):
        for count in range(1, min(n, 4)+1):
            for beta in (Fraction(1, 4), Fraction(1, 2), Fraction(2, 3)):
                law = Counter()
                success = Counter()
                for mask in product(range(2), repeat=n):
                    H = sum(mask)
                    mass = beta**H * (1-beta)**(n-H)
                    # Uniformly order hits first, then the remaining positions.
                    for chosen in combinations(range(n), count):
                        t = sum(mask[i] for i in chosen)
                        if t != min(H, count):
                            continue
                        prob = mass / (comb(H, t)*comb(n-H, count-t))
                        law[chosen] += prob
                        if H >= count:
                            success[chosen] += prob
                assert sum(law.values()) == 1
                assert set(law.values()) == {Fraction(1, comb(n, count))}
                assert len(set(success.values())) == 1
                checks += len(law)
    return checks


def live():
    # One bundle with two slots. Check the lift and the conditional wire law.
    checks = 0
    for d in (1, 2, 3):
        highs = list(combinations(range(2*d), d))
        for bit in (0, 1):
            law = Counter()
            for slot, H, J in product(range(2), highs, highs):
                for pos in set(range(2*d))-set((H, J)[slot]):
                    lift = [set(H), set(J)]
                    if bit:
                        lift[slot].add(pos)
                    law[tuple(tuple(sorted(S)) for S in lift), slot, pos] += 1
            lifts = Counter()
            for (lift, slot, pos), copies in law.items():
                assert copies == 1 and (pos in lift[slot]) == bool(bit)
                lifts[lift] += copies
            assert set(lifts.values()) == {d+1 if bit else 2*d}
            checks += len(law)
    return checks


if __name__ == "__main__":
    print("selector cases, mask marginals, live placements", parts(), first_hits(), live())
