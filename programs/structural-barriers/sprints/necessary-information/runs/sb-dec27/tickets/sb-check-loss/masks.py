"""Independent occupancy, load and private list controls. Run with assertions."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product


def occupancy():
    shapes = uneven = 0
    for h in range(2, 6):
        for q in range((h+1)//2, h+1):
            masks = list(map(frozenset, combinations(range(h), q)))
            for a, b in product(masks, repeat=2):
                # Arbitrary original supports contained in these padded sets.
                for u, v in product(range(1, 1 << q), repeat=2):
                    left = {i for j, i in enumerate(sorted(a)) if u >> j & 1}
                    right = {i for j, i in enumerate(sorted(b)) if v >> j & 1}
                    if len(left | right) <= q:
                        assert len(a ^ b) <= 2*(2*q-len(left)-len(right))
                        uneven += 1
            for c in range(1, h+1):
                peak = 1-Q(q-1, q)**c
                for block in combinations_with_replacement(masks, c):
                    mean = Q(sum(len(set(draw)) for draw in product(*block)), q**c)
                    cost = sum(len(a-b) for a, b in product(block, repeat=2))
                    assert c*q*(mean-q*peak) <= cost
                    # Direct expected potential loss for a uniform letter.
                    cuts = [sum(i in a for a in block) for i in range(h)]
                    assert sum(c*c - s*s - (c-s)**2 for s in cuts) == 2*cost
                    shapes += 1
    print("Mask multisets and legal padded pairs:", shapes, uneven)


def load_test():
    checks = 0
    for h in range(1, 10):
        for mask in range(1 << (h-1)):
            starts = [0] + [i for i in range(1, h) if mask >> (i-1) & 1]
            parts = [j-i for i, j in zip(starts, starts[1:]+[h])]
            for g in range(1, h+1):
                loads = [0]*g
                for c in parts:
                    loads[loads.index(min(loads))] += c
                assert max(loads)*g <= h+g*max(parts)
                # The sum of the largest r bounds every r-subset.
                for r in range(1, g+1):
                    assert g*sum(sorted(loads, reverse=True)[:r]) <= r*(h+g*max(parts))
                    checks += 1
    print("Ordered loads and active bin counts:", checks)


# Three disjoint Fano planes. Row zero is exceptional. Either keep each
# copy together, or rotate the last row of each copy to the next bin.
H = 21
BATCHES = [tuple(sorted(7*c+(i+j) % 7 for j in (0, 1, 3)))
           for c in range(3) for i in range(7)]
REQUESTS = BATCHES + [(i,) for i in range(H)]
LISTS = [set(range(H)) - {2*i, 2*i+1} for i in range(8)]


def sender(x, bin_of, active):
    # One exception name in radix H, then two names in radix eight.
    name = x[0]
    for z in active:
        needs = {x[i] for i in range(1, H) if bin_of[i] == z}
        assert len(needs) <= 7
        name = 8*name + next(i for i, values in enumerate(LISTS) if needs <= values)
    assert name < H*64 <= 1 << H
    return name


def observer(name, bin_of, active, request, table):
    # It sees no word. The pivot is determined by the request.
    lists = {}
    for z in reversed(active):
        name, i = divmod(name, 8)
        lists[z] = LISTS[i]
    keep = {name}
    pivot = next((i for i in request if i != 0), None)
    if pivot is not None and bin_of[pivot] in lists:
        keep.update(lists[bin_of[pivot]])
    spare = [j for j in range(H) if j not in keep]
    assert spare
    # Be adversarial at every unspecified position. Retain even parity.
    extension = table ^ sum(1 << j for j in spare)
    if extension.bit_count() & 1:
        extension ^= 1 << spare[-1]
    return extension % (1 << (H-1))


def reader(report, addressed):
    assert 0 <= report < 1 << (H-1)
    full = report | ((report.bit_count() & 1) << (H-1))
    return tuple((full >> j) & 1 for j in addressed)


def protocol():
    assert len(set(BATCHES)) == H
    assert Counter(i for s in BATCHES for i in s) == Counter({i: 3 for i in range(H)})
    assert max(Counter(e for s in BATCHES for e in combinations(s, 2)).values()) == 1
    trials = 0
    for move in (0, 1):
        bin_of = {i: (i//7+move*(i % 7 == 6)) % 3 for i in range(1, H)}
        rates = []
        for word in [list(range(H)), [20]+[0]*(H-1), [3]*H, [i % 4 for i in range(H)]]:
            for table in (0, 2**H-1, (2**H-1)//3):
                success = Counter()
                for active in combinations(range(3), 2):
                    name = sender(word, bin_of, active)
                    for s in REQUESTS:
                        addresses = [word[i] for i in s]
                        report = observer(name, bin_of, active, s, table)
                        answers = reader(report, addresses)
                        errors = sum(a != (table >> j & 1) for a, j in zip(answers, addresses))
                        allowed = move if len(s) == 3 else 0
                        pivot = next((i for i in s if i != 0), None)
                        if pivot is None or bin_of[pivot] in active:
                            assert errors <= allowed
                        success[s] += errors <= allowed
                        trials += 1
                rates.extend(Q(success[s], 3) for s in REQUESTS)
        assert min(rates) == Q(2, 3)
        print("Batch allowance and worst sampled success:", move, min(rates))
    print("Protocol cases:", trials)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    occupancy()
    load_test()
    protocol()
