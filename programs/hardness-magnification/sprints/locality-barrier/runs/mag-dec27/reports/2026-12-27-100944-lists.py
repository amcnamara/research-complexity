"""Finite incidence, block-label and negative-input checks. Python 3, no packages."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random


def syndrome(bits):
    # Two copies of K(2,3) plus four individually reported coordinates.
    result = (bits >> 12) << 10
    for edge in range(12):
        if bits >> edge & 1:
            c, e = divmod(edge, 6)
            result ^= (1 << (5*c + e//3)) | (1 << (5*c + 2 + e % 3))
    return result


def flags(x, blocks):
    return sum(1 << i for i, block in enumerate(blocks) if x & block)


def graph_control():
    k = 4
    record = [syndrome(x) for x in range(1 << 16)]
    even = [x for x, value in enumerate(record) if not value]
    assert Counter(x.bit_count() for x in even) == {0: 1, 4: 6, 8: 9}
    # Disjoint record classes with specified representatives.
    centers = (0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512)
    by_record = {record[x]: x for x in centers}
    assert len(by_record) == len(centers)
    catalog = {x ^ change for x in centers for j, change in enumerate(even)
               if change.bit_count() <= k and (j == 0 or (j + x) % 3)}
    assert all((x ^ by_record[record[x]]).bit_count() <= k for x in catalog)

    rng = Random(100944)
    totals = Counter()
    # Include a partition with an eight-edge even set in only four blocks.
    orders = [rng.sample(range(16), 16) for _ in range(64)]
    orders.append([2, 5, 4, 11, 0, 6, 14, 8, 10, 7, 9, 3, 13, 15, 12, 1])
    for order in orders:
        blocks = [sum(1 << i for i in order[b:b+2]) for b in range(0, 16, 2)]
        names = {flags(d, blocks): d for d in even}
        if len(names) != len(even):
            totals["bad partitions"] += 1
            continue
        totals["good partitions"] += 1
        # Every >2k set needs >k blocks here by capacity.
        for x, z in enumerate(record):
            valid = z in by_record
            center = by_record.get(z, 0)
            support = flags(x ^ center, blocks)
            small = support.bit_count() <= k
            delta = names.get(support)
            if valid and small:
                assert delta is not None and center ^ delta == x
                if delta.bit_count() > k:
                    totals["large differences in few blocks"] += 1
            eligible = small and delta is not None and (center ^ delta) in catalog
            assert (valid and eligible) == (x in catalog)
            totals["inputs"] += 1
            totals["false with record alone"] += valid and x not in catalog
            totals["false without record check"] += eligible and not valid
    assert all(totals[key] > 0 for key in (
        "bad partitions", "good partitions", "large differences in few blocks",
        "false with record alone", "false without record check"))
    print("catalog", len(catalog), dict(totals))


def count_guard():
    # A linear map with all-ones kernel, injective on weight at most four.
    def sketch(x):
        return (x & 511) ^ (511 if x >> 9 else 0)
    light = {sketch(x): x for x in range(1024) if x.bit_count() <= 4}
    assert len(light) == sum(comb(10, i) for i in range(5))
    assert sketch(1023) == sketch(0)
    print("overweight aliases", sum(x.bit_count() > 4 and sketch(x) in light
                                     for x in range(1024)))


def supports():
    # A vertex parity is one carried affine bit. Count zero labels on a sparse ball.
    edges = [(2*i, 2*i+1) for i in range(12)]
    for count in range(4):
        for subset in combinations(edges, count):
            x = sum((1 << a) | (1 << b) for a, b in subset)
            assert x.bit_count() == 2*count
            assert all(((x >> a) ^ (x >> b)) & 1 == 0 for a, b in edges)
    print("sparse kernel choices", sum(comb(len(edges), j) for j in range(4)))


if __name__ == "__main__":
    graph_control()
    count_guard()
    supports()
