"""Both modes on every three-supplier family with one ordinary rectangle."""
from itertools import product, combinations


def test():
    triples = draws = answers = errors = 0
    # Each question is identified by its supplier support.
    # The ordinary rectangle is U times every question containing U.
    # Cover each remaining incidence by two half-weight copies of its cell.
    for supports in combinations(range(1, 8), 3):
        for block in ((0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (0, 1, 2)):
            if any(block[i] == block[j] and not (u & v)
                   for i, u in enumerate(supports) for j, v in enumerate(supports)):
                continue
            for left, cell, ones in product(range(1, 8), range(1, 8), range(8)):
                demands = {}
                d = [set(), set()]
                used = [False, False]
                for i, u in enumerate(supports):
                    if not u & cell or u & ones not in (0, u):
                        continue
                    bit = int(bool(ones & u))
                    demands[i] = bit
                    ordinary = left if left & u == left else 0
                    if ordinary & cell:
                        used[bit] = True
                    if u & cell & ~ordinary:
                        d[bit].add(block[i])
                assert d[0].isdisjoint(d[1])
                triples += 1
                # An arbitrary choice of the side tests the decoding rules
                # without imposing asymptotic inequalities in the tiny model.
                for side in (0, 1):
                    for sample in range(8):
                        if used[side] and not left & sample:
                            continue
                        big_ok = not any(used) or bool(sample & left)
                        draws += 1
                        for i, bit in demands.items():
                            seen = sample & supports[i]
                            explicit = (int(bool(ones & seen)) if seen else
                                        side if block[i] in d[side] else 1-side)
                            assert explicit == bit
                            answers += 1
                            if not seen:
                                for table in range(8):
                                    if any((table >> b & 1) != val
                                           for val in (0, 1) for b in d[val]):
                                        continue
                                    if table >> block[i] & 1 != bit:
                                        assert not big_ok
                                        errors += 1
                # At every split, check survival of the two kinds of charge.
                for val in range(2):
                    child = cell & (ones if val else 7 ^ ones)
                    if used[1-val]:
                        assert not left & child
                    live = sum(((u & cell) & ~(left if u & left == left else 0)).bit_count()
                               for u in supports)
                    keep = sum(((u & child) & ~(left if u & left == left else 0)).bit_count()
                               for u in supports)
                    assert live - keep >= len(d[1-val])
    assert errors
    return triples, draws, answers, errors


def anchors():
    count = 0
    for n in (4, 6, 8, 10, 12):
        cuts = [set(b) for b in combinations(range(n), n//2)]
        for x, other, exclusion in product(range(n), repeat=3):
            if exclusion in (x, other):
                continue
            full = [b for b in cuts if x in b and exclusion not in b]
            both = sum(other in b for b in full)
            assert 2*both == (2 if other == x else 1)*len(full)
            count += 1
    return count


if __name__ == "__main__":
    print("configurations, lists, explicit answers, unsafe fallback failures", test())
    print("common weights", anchors())
