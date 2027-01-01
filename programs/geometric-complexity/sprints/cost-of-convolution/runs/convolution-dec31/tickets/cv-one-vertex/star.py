"""Fixed finite controls. Test signed subsets, distinct pair averages,
and specified exposing polynomials. All computations use integers.
"""

from itertools import combinations, permutations
from math import comb, factorial, prod


def euler_codes(m):
    """No restriction to attainable boundary ties in the apex case."""
    count = 1 << m
    apex = 1 << count
    base = apex - 1
    whole = base | apex
    # Each mask lists the vertices on one marked row.
    masks = [apex, base]
    for bit in range(m):
        for value in (0, 1):
            matching = sum(1 << i for i in range(count) if (i >> bit) & 1 == value)
            masks.append(apex | matching)
    totals = {}
    feasible = 0
    for label in range(1 << len(masks)):
        left = whole
        for i, mask in enumerate(masks):
            if label & (1 << i):
                left &= mask
        if left:
            feasible += 1
            totals[left] = totals.get(left, 0) + (-1) ** (label.bit_count() + m + 1)
    assert totals[apex] == 1
    assert all(totals[1 << i] == 1 and totals[apex | (1 << i)] == -1
               for i in range(count))
    faces = [1 << i for i in range(count)]
    faces.extend(apex | subset for subset in range(1 << count))
    for face in faces:
        jump = sum(w for left, w in totals.items() if left & face == left)
        assert jump == 1
        # Only the visible labels remain in the short expansion.
        inside = (face & base).bit_count()
        short = inside + int(bool(face & apex)) * (1 - inside)
        assert short == jump
    # An interval's feasible faces with signs for two endpoint marks.
    for win in (1, 3):
        assert sum(w for face, w in ((3, 1), (1, -1), (2, -1)) if face & win == face) == -1
    return feasible, len(faces)


def moment_table(d, n):
    """Prescribed zeros of the negative product of squared differences."""
    k = d // 2
    traces = set()
    for roots in combinations(range(n), k):
        coeff = [1]
        for root in roots:
            for _ in range(2):
                new = [0] * (len(coeff) + 1)
                for j, c in enumerate(coeff):
                    new[j] -= root * c
                    new[j + 1] += c
                coeff = new
        assert len(coeff) <= d + 1
        zeros = []
        for t in range(n):
            value = sum(c * t ** j for j, c in enumerate(coeff))
            assert value == prod((t - root) ** 2 for root in roots) >= 0
            if not value:
                zeros.append(t)
        assert tuple(zeros) == roots
        traces.add(tuple(zeros))
    assert len(traces) == comb(n, k)
    return len(traces)


def squared_table(d):
    """Check the specified prefix ties and the midpoint truncation."""
    traces = set()
    for order in permutations(range(d)):
        prefix = [0]
        for i in order:
            prefix.append(prefix[-1] | (1 << i))
        ties = []
        for mask in range(1 << d):
            loss = sum(2 * j + 1 for j, i in enumerate(order) if mask & (1 << i))
            loss -= mask.bit_count() ** 2
            assert loss >= 0
            if not loss:
                ties.append(mask)
        assert ties == prefix
        traces.add(tuple(ties))
    assert len(traces) == factorial(d)
    pairs = 0
    for x, y in combinations(range(1 << d), 2):
        twice = [((x >> i) & 1) + ((y >> i) & 1) for i in range(d)]
        assert sum(1 - abs(1 - v) for v in twice) == (x ^ y).bit_count() >= 1
        pairs += 1
    return len(traces), pairs


if __name__ == "__main__":
    for m in range(1, 4):
        print("bits, feasible labels, tests", m, *euler_codes(m))
    for dim in (4, 6, 8):
        print("dimension, cyclic ties", dim, moment_table(dim, 16))
    for dim in range(2, 7):
        print("bits, prefix ties, pairs", dim, *squared_table(dim))
