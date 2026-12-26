"""Finite incidence, counting and selector checks for native placements."""
from itertools import combinations, product
from math import comb


def incidence(v, k):
    """Parallel truth tables over every k-subset, using one bit per subset."""
    labels = list(combinations(range(v), 2))
    rows = list(combinations(range(v), k))
    contains = [sum(1 << i for i, row in enumerate(rows) if a in row)
                for a in range(v)]
    inside = [contains[a] & contains[b] for a, b in labels]
    all_rows = (1 << len(rows)) - 1
    masks = [(1 << a) | (1 << b) for a, b in labels]
    live = {0: all_rows, **{1 << a: c for a, c in enumerate(contains)},
            **dict(zip(masks, inside))}

    def test(links):
        assert len(links) == len(labels) == len(set(links))
        h = 1 + max(q for p, q in links)
        common = [(1 << v) - 1] * h
        reached = [0] * h
        for (p, q), label, row_mask in zip(links, masks, inside):
            assert 0 <= p < q
            for i in (p, q):
                common[i] &= label
                reached[i] |= row_mask
        closed = covered = exact = True
        for (p, q), label, row_mask in zip(links, masks, inside):
            closed &= reached[p] & reached[q] == row_mask
            covered &= common[p] | common[q] == label
            exact &= live[common[p]] & live[common[q]] == row_mask
        return closed, covered, exact

    return labels, test


def placements():
    v = 7
    labels, test = incidence(v, 4)
    n = len(labels)
    # Direct, all private on the right, and a split of each old vertex.
    assert all(test(labels))
    assert all(test([(0, 1 + i) for i in range(n)]))
    assert all(test([(2*a + b % 2, 2*b + a % 2) for a, b in labels]))
    # All ways to share either endpoint of the first edge with up to
    # two further inputs each. All other inputs keep a private endpoint.
    rest = range(1, n)
    total = valid = 0
    for i, j in product(range(3), repeat=2):
        for left in combinations(rest, i):
            for right in combinations(sorted(set(rest) - set(left)), j):
                links = [(0, 1)] + [(0 if r in left else 1 if r in right else 2,
                                     2 + r) for r in rest]
                closed, covered, exact = test(links)
                assert closed == covered == exact
                total += 1
                valid += covered
    assert 0 < valid < total
    # The bound k >= 4 matters. The extra incident labels are disjoint.
    labels, test = incidence(5, 3)
    links = [(2, 3 + i) for i in range(len(labels))]
    for label, pos in [((0, 1), (0, 1)), ((1, 2), (0, 3)), ((3, 4), (1, 12))]:
        links[labels.index(label)] = pos
    assert test(links) == (True, False, False)
    print("two endpoint tests", total, "valid", valid, "k=3 exception checked")


def records(v):
    # Evaluate the specified bit relations on every input. Compare the
    # integer at the root with the population and count available records.
    width = 1 << (v - 1).bit_length()
    for x in range(1 << v):
        values = [[(x >> i) & 1] for i in range(width)]
        adders = 0
        while len(values) > 1:
            level = []
            for a, b in zip(values[::2], values[1::2]):
                out = []
                carry = 0
                for ai, bi in zip(a, b):
                    adders += 1
                    carry, low = divmod(ai + bi + carry, 2)
                    out.append(low)
                level.append(out + [carry])
            values = level
        assert sum(bit << i for i, bit in enumerate(values[0])) == x.bit_count()
        assert 2*width + 8*adders + 1 <= 37*v
    return 1 << v


def capacity():
    count = 0
    for v in range(24, 10_001):
        k, n = (v + 1)//2, comb(v, 2)
        m = comb(k, 2)
        assert 3*m <= n and 3*(m + (v-k)*(k-2) - 1) >= 2*n
        for h in (v, n + 1, 2*n):
            for parity in (0, 1):
                limit = 37*v + 3*h
                big = 64*limit + parity
                target, bits = (big + 1)//2, comb(big, 2)
                # Extremize the two bounds independently over part counts
                # and excess vertices. All data edges count toward the upper.
                assert 3*comb(target + limit, 2) <= bits
                floor = comb(target - limit, 2)
                extra = (big - target - limit)*(target - 2)
                assert 3*(floor + extra) >= 2*bits
                count += 1
    print("capacity checks including both parities", count)


def selector():
    count = 0
    for v in range(3, 18):
        n = comb(v, 2)
        for width in range(1, n + 3):
            blocks = (n + width - 1)//width
            q = (blocks - 1).bit_length()
            start = [min(1 + width*i, n + 1) for i in range(1 << q)]
            for w in range(n + 1):
                active = [True]
                negations = 0
                while len(active) < len(start):
                    step = len(start)//len(active)
                    right = any(a and w >= start[i*step + step//2]
                                for i, a in enumerate(active))
                    left = not right
                    negations += 1
                    active = [a and b for a in active for b in (left, right)]
                assert negations == q
                assert sum(active) == 1
                selected = [i for i, a in enumerate(active) if a and w >= 1]
                assert selected == ([(w-1)//width] if w else [])
                count += 1
    print("selector tests", count)


if __name__ == "__main__":
    placements()
    print("addition tests", sum(records(v) for v in range(3, 13)))
    capacity()
    selector()
