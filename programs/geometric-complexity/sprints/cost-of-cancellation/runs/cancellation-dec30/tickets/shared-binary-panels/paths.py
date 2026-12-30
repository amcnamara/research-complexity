"""Finite tests of the simultaneous switch criterion and collision counts."""
from collections import Counter
from itertools import combinations, product


def projection_checks():
    # Four labels and all two-label projections as positions.
    labels = range(4)
    splits = range(1, 15)
    positions = list(combinations(labels, 2))
    tags = [{a: ((a >> i) & 1) + 2*((a >> j) & 1) for a in splits}
            for i, j in positions]

    def common(group):
        for tag in tags:
            requested = {tag[a]: a for a in group}
            if len(requested) == len(set(group)):
                # One positive weight. Every switch is a four-bit word.
                vectors = [requested.get(b, 0) for b in range(4)]
                assert all((vectors[tag[a]] ^ a).bit_count() == 0 for a in group)
                return True
            # No positive weight is possible here, even with fractional
            # switches. Two zero deficits would disagree on one bit.
            a, b = next((a, b) for a, b in combinations(group, 2)
                        if a != b and tag[a] == tag[b])
            assert (a ^ b).bit_count() > 0
        return False

    triples = list(combinations(splits, 3))
    assert all(common(g) for g in triples)
    cubes = 0
    for i, j in positions:
        for fixed in range(16):
            if fixed & ((1 << i) | (1 << j)):
                continue
            group = [a for a in splits if a & ~((1 << i) | (1 << j)) == fixed]
            assert common(group)
            cubes += 1
    star = [8, 9, 10, 12]
    assert all(common(g) for g in combinations(star, 3))
    assert not common(star)
    return len(triples), cubes, len(star)


def collisions():
    # All linear maps on four bits, then all lists of four distinct
    # vectors up to choice of an origin. Store just the nonzero kernel.
    kernels = Counter()
    for images in product(range(16), repeat=4):
        table = [0]
        for x in images:
            table += [x ^ y for y in table]
        kernels[sum(1 << i for i in range(1, 16) if table[i] == 0)] += 1
    total = sum(kernels.values())
    assert total == 16**4

    def failed(mask):
        return sum(count for k, count in kernels.items() if k & mask)

    assert all(16*failed(1 << i) == total for i in range(1, 16))
    worst = count = 0
    for rest in combinations(range(1, 16), 3):
        diff = {a ^ b for a, b in combinations((0,)+rest, 2)}
        bad = failed(sum(1 << d for d in diff))
        assert 16*bad <= len(diff)*total
        worst = max(worst, bad)
        count += 1
    for axes in combinations(range(4), 3):
        support = sum(1 << i for i in axes)
        bad = failed(sum(1 << x for x in range(1, 16) if not x & ~support))
        assert 16*bad <= 7*total
    return total, count, worst


if __name__ == "__main__":
    print("triples, coordinate cubes, incompatible list size", projection_checks())
    print("maps, translated lists, maximum failures", collisions())
