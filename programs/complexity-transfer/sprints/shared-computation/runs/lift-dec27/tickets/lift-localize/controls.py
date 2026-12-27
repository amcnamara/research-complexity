"""Finite adverse tests for column concentration, ranges and child covers."""

from itertools import product


def restrictions(n):
    # Truth sets are integer bit masks. A free bit has two distinct codes.
    for pattern in product((0, 1, None), repeat=n):
        event = sum(
            1 << word
            for word in range(1 << n)
            if all(b is None or (word >> i) & 1 == b for i, b in enumerate(pattern))
        )
        yield event, 2 ** pattern.count(None), n - pattern.count(None)


def hit_counts(n):
    tests = list(restrictions(n))
    assert sum(weight for _, weight, _ in tests) == 4**n
    for event in range(1 << (1 << n)):
        hits = sum(weight for test, weight, _ in tests if event & test)
        assert hits**2 >= event.bit_count() * 8**n
        yield hits


def nested_lists():
    hits = list(hit_counts(2))
    tests = list(restrictions(2))
    domains = [
        tuple(sum(1 << j for j, k in enumerate(age) if k > i) for i in range(3))
        for age in product(range(4), repeat=4)
    ]
    cases = 0
    for rules in product(tests, repeat=3):
        x, y, z = (test for test, _, _ in rules)
        width = max(w for _, _, w in rules)
        first = (x, y & ~x, z & ~(x | y))
        assert sum(hits[e] for e in first) <= 4**width * 4**2
        for u, v, w in domains:
            joint = (u & x, v & y, w & z)
            cover = joint[0] | joint[1] | joint[2]
            assert cover == ((u & first[0]) | (v & first[1]) | (w & first[2]))
            # After clearing denominators, union mass ≤ 4^width sqrt(max cell mass).
            largest = max(a.bit_count() for a in joint)
            assert cover.bit_count() ** 2 <= 4 * 16**width * largest
            cases += 1
    return cases


def extremes():
    # All 2^t cylinders of exact length t on a common set of bits are disjoint.
    for t in range(1, 7):
        cells = [event for event, _, width in restrictions(t) if width == t]
        assert len(set(cells)) == 2**t and all(c.bit_count() == 1 for c in cells)
    # Decreasing sets supported on words of Hamming weight one.
    n = 15
    domain = {1 << j for j in range(n)}
    seen = set()
    for j in range(n):
        cell = {word for word in domain if word & (1 << j)}
        assert cell == {1 << j} and seen.isdisjoint(cell)
        seen.update(cell)
        domain -= cell
    assert len(seen) == n and n**3 <= 8**3 * 2**(2 * n)
    # Without nesting, each domain is one different word, test is always true.
    # For t=1, eta=2^-12, the claimed bound would be 1/2 for a union of mass 1.
    bad = [{i} for i in range(2**12)]
    assert len(set.union(*bad)) == 2**12 and 8**3 * 2**3 == 2**12


def covers():
    # Restrict both children to the parent, preserving arbitrary overlap.
    count = overlap = 0
    for a, b, c, d in product(range(8), repeat=4):
        if all(((a >> i) & (b >> j) | (c >> i) & (d >> j)) & 1
               for i, j in product(range(3), repeat=2)):
            count += 1
            overlap += bool((a & c) and (b & d))
            assert max(min(a.bit_count(), b.bit_count()), min(c.bit_count(), d.bit_count())) >= 2
    return count, overlap


def zero_blocks():
    total = 0
    for n, m, s in [(1, 3, 2), (2, 3, 2), (3, 4, 2), (3, 4, 3), (4, 3, 3)]:
        rows = list(product(range(s), repeat=n))
        cut = (1 << s) - 1
        bad = 0
        for y in product(range(1 << m), repeat=n):
            if any((block & cut) == 0 for block in y):
                assert all(any((y[i] >> x[i]) & 1 == 0 for i in range(n)) for x in rows)
                bad += 1
        assert bad == ((1 << (s * n)) - (2**s - 1)**n) * 2**((m - s) * n)
        assert bad * (2**s + n) >= n * 2**(m * n)
        total += bad
    return total


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions for this test")
    print("4-bit events", sum(1 for _ in hit_counts(4)))
    print("2-bit lists with decreasing domains", nested_lists())
    extremes()
    print("disjoint, nested singleton, nonnested controls passed")
    print("3 by 3 ordered covers, overlapping", *covers())
    print("tables with zero blocks", zero_blocks())
