"""Checks of the projection signs on two fixed four-block controls."""
from itertools import combinations, product
from random import Random

nblocks = 4
blocks = tuple(range(nblocks))
root = frozenset(blocks)
bags = [frozenset(I) for k in range(1, nblocks+1) for I in combinations(blocks, k)]
splits = {s: [(a, s-a) for a in bags if a < s and min(s) in a] for s in bags}
rng = Random(418)


def signs(s, row):
    return frozenset({(-1, -1, 1)} | {(j, x, int(row[j] == x)) for j in s for x in range(3)})


def check(wins):
    # Each block chooses a single one of three positions. The high offers
    # choices 0,1 in each block. Every win has at least one 2.
    assert all(2 in w for w in wins)
    per_bag = {s: {tuple(x if j in s else -1 for j, x in enumerate(w)) for w in wins}
               for s in bags}
    packets = {s: {w: signs(s, w) for w in per_bag[s]} for s in bags}
    partial = {(t, w): signs(t, w) for s in bags for w in per_bag[s]
               for pair in splits[s] for t in pair}
    options = {s: {w for w in per_bag[s] if 2 not in w} for s in bags}
    assert not options[root]
    maps_good = compared = collided = accepted = 0
    can_build = {}
    for s in bags:
        can_build[s] = len(options[s]) <= 2 and (
            len(s) == 1 or any(can_build[a] and can_build[b] for a, b in splits[s]))
    for _ in range(24):
        maps = {s: {w: rng.randrange(4) for w in per_bag[s]} for s in bags}
        good = all(len({maps[s][w] for w in choices}) == len(choices)
                   for s, choices in options.items() if len(choices) <= 2)
        maps_good += good
        for row in [None, *wins]:
            slots = {}
            for s in bags:
                sources = []
                if len(s) == 1:
                    j, = s
                    sources = [options[s] if row is None else {
                        w for w in per_bag[s] if w[j] == row[j]}]
                for a, b in splits[s]:
                    # Finite positive DNF on the two child packets, including
                    # the occupied flags. Each output term has a genuine row.
                    sources.append({w for w, pack in packets[s].items()
                                    if all(any(partial[t, w] <= v for v in slots[t])
                                           for t in (a, b))})
                images = []
                for choices in sources:
                    by_label = [set() for _ in range(4)]
                    for w in choices:
                        by_label[maps[s][w]].update(packets[s][w])
                    images.append(by_label)
                slots[s] = [set.intersection(*column) for column in zip(*images)]
                collided += sum(len(col) > 3*len(s)+1 for col in slots[s])
                if row is None:
                    if good and can_build[s]:
                        for i, flags in enumerate(slots[s]):
                            desired = [w for w in options[s] if maps[s][w] == i]
                            assert len(desired) <= 1
                            assert not flags or (desired and flags <= packets[s][desired[0]])
                else:
                    actual = tuple(x if j in s else -1 for j, x in enumerate(row))
                    assert packets[s][actual] <= slots[s][maps[s][actual]]
                compared += 1
            if row is None:
                accepted += any(slots[root])
                assert not good or not can_build[root] or not any(slots[root])
    assert maps_good
    print("buildable, good lists, comparisons, mixed slots, high acceptances",
          can_build[root], maps_good, compared, collided, accepted)


if __name__ == "__main__":
    check([w for w in product((0, 2), repeat=nblocks) if 2 in w])
    check([w for w in product((0, 1, 2), repeat=nblocks) if 2 in w])
