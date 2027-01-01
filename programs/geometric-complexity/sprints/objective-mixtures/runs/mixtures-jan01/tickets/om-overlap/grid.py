"""Check fixed common-winner mask families using integer grid coordinates."""
from itertools import combinations, product


def square(a, b):
    return sum((y - x) ** 2 for x, y in zip(a, b))


def symbol(edge, p, m):
    a, b = edge
    return (p, *(x * (m + 1 - p) + y * p for x, y in zip(a, b)))


def g(t):
    return (t - 1) * (t - 2) // 2


def check(d, side, radius_sq, m, all_subsets):
    grid = list(product(range(side), repeat=d))
    slots = [(a, b) for a in grid for b in grid if square(a, b) == radius_sq]
    data = {e: [symbol(e, p, m) for p in range(1, m + 1)] for e in slots}
    coordinates = set().union(*data.values())
    r = max(m + 2, (len(coordinates) + 2 * len(grid) + 1) // 2)
    assert len(coordinates) + 2 * len(grid) <= 2 * r
    pin = ("pin",)
    fillers = [("pad", p) for p in range(r - 1)]
    anchor = set(fillers) | {pin}
    collision_count = 0
    for e, h in combinations(slots, 2):
        common = set(data[e]) & set(data[h])
        if common:
            assert len(common) == 1
            assert square(e[0], h[1]) < radius_sq
            assert square(h[0], e[1]) < radius_sq
            collision_count += 1

    payloads = list(product((0, 1), repeat=m))
    masks = []
    words = []
    for e in slots:
        a, b = e
        head = {("right", j) for j in grid if j != b}
        head |= {("left", i) for i in grid if i != a and (i, b) in data}
        for y in payloads:
            part = {label for label, bit in zip(data[e], y) if bit}
            word = head | part | {pin}
            assert len(anchor & word) == 1
            words.append((e, y, word))
            if all_subsets or sum(y) == m // 3:
                mask = {("left", a), ("right", b)} | part
                mask.update(fillers[:r - len(mask)])
                assert len(mask) == r
                masks.append((e, y, mask))

    assert len({frozenset(mask) for _, _, mask in masks}) == len(masks)
    buckets = [0, 0, 0]
    for e, a, mask in masks:
        for h, y, word in words:
            hits = len(word & mask)
            if h == e:
                assert hits == sum(x * z for x, z in zip(a, y))
                buckets[0] += 1
            else:
                assert hits in (1, 2) and g(hits) == 0
                buckets[hits] += 1
    print(f"d={d}, side={side}, radius²={radius_sq}, m={m}, "
          f"r={r}, {len(slots)} slots, {collision_count} intersecting pairs, "
          f"own and cross (one, two) = {buckets}")


if __name__ == "__main__":
    check(2, 3, 2, 3, True)
    check(1, 8, 9, 5, True)
    check(2, 4, 5, 6, False)
