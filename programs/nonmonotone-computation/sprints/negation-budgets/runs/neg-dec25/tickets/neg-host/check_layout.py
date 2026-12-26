"""Finite wiring and packing controls. No matching decision procedure."""
from collections import Counter


def length(p, h):
    return 1 << (p + 2 * h)


def cohorts(p, j):
    """Yield (start, end, scale, block size). None denotes the large interval."""
    lo = 1 << j
    mid = lo + lo // 2
    big = length(p, (j - 1 - p) // 2) if j > p else 0
    yield lo, mid, None, big
    for i in range(j - 1):
        size = 1 << (j - 2 - i)
        h = max(0, (((j + 1) << i) - 1).bit_length() - p + 1) // 2
        block = length(p, h)
        yield mid, mid + size, i, block if block <= size else 0
        mid += size


def check_sizes():
    count = 0
    for p in (0, 1, 3, 6, 17, 50):
        for j in range(1, 129):
            last = 1 << j
            # Largest bit length for which j is the last complete shell.
            n = 3 * (1 << (j + 2)) - 1
            for lo, hi, i, block in cohorts(p, j):
                assert lo == last
                last = hi
                cap = hi - lo
                if i is None:
                    if not block:
                        assert cap < 1 << p
                        continue
                    assert block <= cap < 4 * block and 96 * block > n
                else:
                    target = (j + 1) << i
                    if not block:
                        assert cap < (1 << p) or cap < 4 * target
                        continue
                    assert target <= block <= cap and cap % block == 0
                    if target >= 1 << p:
                        assert block < 4 * target
                        copies = cap // block
                        assert n < 192 * (4 ** i) * (j + 1) * copies
                count += 1
            assert last == (1 << (j + 1)) - 1
    return count


def toy_block(h):
    # Three permutation ports and two links per torus point, plus padding.
    # This is a small wiring example. No hardness claim for these permutations.
    q = 1 << h
    block = length(3, h)

    def label(x, y, kind):
        z = sum(((x >> i) & 1) << (2 * i) | ((y >> i) & 1) << (2 * i + 1)
                for i in range(h))
        return (z << 3) + kind

    pairs, edges = {}, set()
    coverings = [set() for _ in range(3)]
    for x in range(q):
        for y in range(q):
            row = [label(x, y, k) for k in range(8)]
            moves = [((x + y + 1) % q, y), (x, (y - x) % q), (x, y)]
            for k, (a, b) in enumerate(moves):
                external = (row[k], label(a, b, k))
                edges.add(external)
                coverings[k].add(external)
                for link in range(2):
                    port = row[link if link < k else link + 1]
                    side = row[3 + link]
                    coverings[k].update([(port, side), (side, port)])
            # On the right, put the mate of each left vertex at that vertex's index.
            pairs[row[0]] = label(*moves[0], 0)
            for k in range(2):
                link = row[3 + k]
                for port in row[k:k + 2]:
                    edges.update([(port, link), (link, port)])
                pairs[row[k + 1]] = link
                pairs[link] = row[k + 1]
            for v in row[5:]:
                pairs[v] = v
                edges.add((v, v))
                for cover in coverings:
                    cover.add((v, v))
    assert set.union(*coverings) == edges
    for cover in coverings:
        assert len(cover) == block
        for side in range(2):
            assert {e[side] for e in cover} == set(range(block))
    if q > 1:
        # The first unswapped row cannot match within the one-row prefix.
        assert (0, 0) not in edges and (0, label(1, 0, 0)) in edges
    inverse = {v: u for u, v in pairs.items()}
    assert len(inverse) == len(pairs) == block
    assert set(pairs.items()) <= edges
    graph = {(u, inverse[v]) for u, v in edges}
    assert all((u, u) in graph for u in range(block))
    for side in (0, 1):
        assert max(Counter(e[side] for e in graph).values()) <= 3
    assert {(u, pairs[v]) for u, v in graph} == edges
    return graph


def check_prefix():
    total = 0
    for h in range(4):
        graph = toy_block(h)
        size = length(3, h)
        slots = [[] for _ in range(size)]
        for u, v in graph:
            slots[u].append(v)
        for u, row in enumerate(slots):
            row.sort(key=lambda v: (v != u, v))
        # Filtering by an induced prefix must not renumber an earlier slot.
        for r in range(1, size + 1):
            named = {(u, v) for u, row in enumerate(slots[:r]) for v in row if v < r}
            assert named == {(u, v) for u, v in graph if u < r and v < r}
            assert all(slots[u][0] == u for u in range(r))
            # Old rows may now point out of prefix. With new rows forced
            # diagonal-only, deleting the occupied columns restores the old graph.
            extended = {(u, v) for u, v in graph if u < r or u == v}
            locked = {v for u, v in extended if u >= r}
            assert locked == set(range(r, size))
            assert {(u, v) for u, v in extended if v not in locked} == named
            total += 1
    return total


def check_band():
    # Check every possible core edge count and both extreme counts outside
    # the free blocks. Extra K3,3 edges supply all intermediate weights.
    total = 0
    for n in range(12, 513):
        rows = n // 6
        for core in range(rows, 3 * rows + 1):
            a, b = divmod(4 * n - core, 9)
            for outside in (0, rows):
                add = 2 * n - outside - 3 * a - b
                assert 0 <= add <= 6 * a
                assert outside + 3 * a + b + add == 2 * n
                total += 1
    # Largest legal band ends before weight 3n. Check the last free slot.
    for width in range(2, 1025):
        for size in (1, 2, 4, 8, 16, 64):
            for available in (1, 5, 13, 56):
                free = min(available, (width - 1) // (3 * size))
                assert 3 * size * free < width
                assert free == available or width <= 3 * size * (free + 1)
    return total


if __name__ == "__main__":
    print("nonempty size checks", check_sizes())
    print("induced toy prefixes", check_prefix())
    print("band padding endpoints", check_band())
