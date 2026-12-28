"""Finite weighted packing controls. All capacities and scores use integers."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product


def bands(limit):
    return range(limit.bit_length())


def factor(k, j):
    return 1 << (max(0, k - j) // 2)


def layout(i, length, h):
    """Mix identity, heavy fibres, cyclic shifts and remote targets."""
    u = 1 << (length.bit_length() - 1)
    start = (length + h * i) % u
    if i % 5 == 1:
        return (length,)
    if i % 5 == 2:
        return (length**2 + i,)
    if i % 5 == 3:
        return (2 * u - 1,)
    return tuple(u + (start + a) % u for a in range(h))


def audit(b, eta, tau, first=2, last=9):
    c = 8 * (2 + 4 * b)
    assert eta + tau <= 1
    changes = defaultdict(set)
    per_index = defaultdict(Counter)
    nslots = 0
    for k in range(first, last + 1):
        n = 1 << k
        low = 7 * n // 4
        scores = Counter()
        # H and D are powers of two. Clear a common denominator.
        scale = 1 << (3 * (2 * b * n).bit_length() + 2)
        incident = defaultdict(list)
        for j in bands(2 * b * n):
            u = 1 << j
            d = 2 << int(eta * j)
            h = 1 << int(tau * j)
            assert d * h <= 2 * u
            for i in range(1, d):
                v = 2 << (2 * (i.bit_length() - 1))
                assert scale % (v * h) == scale % (d * h) == 0
                weight = factor(k, j) * (scale // (d * h) + scale // (v * h))
                for length in range(u, min(2 * u, 2 * b * n + 1)):
                    targets = layout(i, length, h)
                    assert len(targets) <= h
                    nslots += 1
                    for r in targets:
                        if low <= r < 2 * n:
                            scores[r] += weight
                            incident[r].append((i, j, length))
        assert sum(scores.values()) <= c * scale * (n // 4)
        r = min(range(low, 2 * n), key=lambda a: (scores[a], a))
        assert scores[r] <= c * scale
        assert (1, k, r) in incident[r]
        for i, j, length in incident[r]:
            u = 1 << j
            assert n <= 8 * c**2 * u**3
            changes[j].add(length)
            per_index[j][i] += 1
    a = c * (4 + (2 * b).bit_length() - 1)
    for j, positions in changes.items():
        d = 2 << int(eta * j)
        h = 1 << int(tau * j)
        assert len(positions) <= a * d * h
        for i, count in per_index[j].items():
            v = 2 << (2 * (i.bit_length() - 1))
            assert count <= a * v * h
    assert all(per_index[j][1] == 1 for j in range(first, last + 1))
    return nslots, sum(map(len, changes.values()))


def exhaustive():
    # Two query shells, two labels, all subsets. The unit for each incident
    # label already includes the maximum list size of the corresponding slot.
    seen = 0
    for lists in product(range(4), repeat=7):
        weights = (8, 6, 6, 5, 5, 3, 3)
        scores = [sum(w for w, s in zip(weights, lists) if (s >> i) & 1)
                  for i in range(2)]
        avg = sum(w * s.bit_count() for w, s in zip(weights, lists))
        r = min(range(2), key=scores.__getitem__)
        assert sum(scores) == avg and 2 * scores[r] <= avg
        for start, end in ((0, 3), (3, 7)):
            number = sum((s >> r) & 1 for s in lists[start:end])
            assert 2 * min(weights[start:end]) * number <= avg
        seen += 1
    return seen


if __name__ == "__main__":
    print("list assignments", exhaustive())
    for k in range(2, 513):
        assert sum((1 << j) * factor(k, j) for j in range(k)) < 2 << k
        assert sum((1 << k) // factor(i, 0) for i in range(k + 1)) < 4 << k
    print("scale pairs", sum(range(2, 513)))
    for b, e, t in ((1, 1, 0), (3, 1, 0), (2, 1, 1), (1, 2, 1)):
        eta, tau = Fraction(e, 3), Fraction(t, 3)
        print("B, eta, tau, slots and distinct changed lengths", b, eta, tau,
              *audit(b, eta, tau))
