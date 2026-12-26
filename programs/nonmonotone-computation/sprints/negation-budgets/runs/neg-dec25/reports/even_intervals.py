"""Check inequalities on component profiles and interval endpoints, not circuit size."""

from itertools import combinations, product


def profiles(n):
    blocks = [(x, y) for x, y in product(range(n + 1), repeat=2)
              if x * y > 0 or x + y == 1]

    def extend(left, right, start):
        if not (left or right):
            yield ()
        for index in range(start, len(blocks)):
            x, y = blocks[index]
            if x <= left and y <= right:
                for tail in extend(left - x, right - y, index):
                    yield ((x, y),) + tail

    return extend(n, n, 0)


def check_components(n):
    count = 0
    for blocks in profiles(n):
        count += 1
        missing = n * n - sum(x * y for x, y in blocks)
        sizes = [x + y for x, y in blocks]
        small = [v for v in sizes if v <= n]
        assert len(sizes) - len(small) <= 1
        assert sum(small) * n <= 4 * missing
        assert all(v % 2 == 0 for v in sizes) == all(v % 2 == 0 for v in small)
        nullity = n * n - missing - 2 * n + len(blocks)
        assert 0 <= nullity <= (n - 1) ** 2
        assert missing <= (n - 1) ** 2 - nullity + 2 * n - 1
    return count


def check_colors(k):
    # Inject the low vertices into k colors. Occupied colors with a crossing
    # edge and vacant colors pass. The other colors form a union of blocks
    # exactly when no edge crosses. Here blocks are paths on consecutive colors.
    count = 0
    for used in range(k + 1):
        for joins in product((False, True), repeat=max(0, used - 1)):
            starts = [0] + [i + 1 for i, j in enumerate(joins) if not j] + [used]
            expected = all((b - a) % 2 == 0 for a, b in zip(starts, starts[1:]))
            passes = True
            for width in range(1, k + 1, 2):
                for subset in combinations(range(k), width):
                    passed = any(p >= used for p in subset) or any(
                        j and ((i in subset) != (i + 1 in subset))
                        for i, j in enumerate(joins))
                    passes &= passed
            assert passes == expected
            count += 1
    return count


def check_intervals(n):
    top = (n - 1) ** 2
    total = 0
    for edge_count, limit in ((True, n * n), (False, top)):
        for a in range(limit + 1):
            if not edge_count:
                shift = (4 * n - 1) ** 2 // 2 - a
                assert 0 <= shift <= (3 * n - 1) ** 2
            for b in range(a, limit + 1):
                r = min((b - a) // 3, (limit - a) // (2 * n))
                if edge_count:
                    r = min(r, max(0, b - n) // 2)
                if not r:
                    continue
                m = n - r
                assert 1 <= m < n
                if edge_count:
                    base = max(m, a)
                    assert m <= base <= m * m
                else:
                    base = a
                    assert 0 <= base <= (m - 1) ** 2
                assert a <= base <= base + 3 * r <= b
                total += 1
    return total


if __name__ == "__main__":
    print("component profiles", sum(check_components(n) for n in range(1, 10)))
    print("colored path profiles", sum(check_colors(k) for k in range(1, 10)))
    print("nonempty placements", sum(check_intervals(n) for n in range(2, 25)))
