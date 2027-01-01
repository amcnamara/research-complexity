"""Exact moment, parity and deletion checks. All subsets at the stated sizes."""
from fractions import Fraction
from itertools import product


def double_checks(m):
    points = list(product(range(m), repeat=3))
    # Each ordered box includes its collapsed versions in the moment.
    pairs = list(product(range(m), repeat=2))
    boxes = []
    for b in product(pairs, repeat=3):
        mask = sum(1 << points.index(x) for x in set(product(*b)))
        boxes.append((mask, mask.bit_count() < 8))
    heights = [((j+1)*(j+3)) % 17 for j in range(len(points))]
    favorable = []
    for i, e in enumerate(points):
        for j, y in enumerate(points):
            if any(a == b for a, b in zip(e, y)):
                continue
            rows = [(sum(t), points.index(tuple(p[b] for p, b in zip(zip(e, y), t))))
                    for t in product((0, 1), repeat=3)]
            delta = sum((-1)**s * heights[k] for s, k in rows)
            if delta >= 0:
                favorable.append(sum(1 << k for _, k in rows))
    for family in range(1 << len(points)):
        size = family.bit_count()
        count = sum(family & b == b for b, _ in boxes)
        degenerate = sum(family & b == b for b, d in boxes if d)
        fav = sum(family & b == b for b in favorable)
        assert size**8 <= count * m**18
        assert degenerate <= 3*m**2 * size
        assert count <= degenerate + 2*fav
    return 1 << len(points)


def deletion(n):
    # One member per surviving support suffices, even with intersections.
    subsets = range(1 << n)
    supports = [s for s in subsets if s.bit_count() >= 2]
    samples = 0
    for idx in range(1 << len(supports)):
        family = [s for j, s in enumerate(supports) if idx & (1 << j)]
        alpha = max(u.bit_count() for u in subsets if not any(u & s == s for s in family))
        for p in (Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)):
            weights = sum(p**x.bit_count() for x in family)
            assert p*n - weights <= alpha
            if 2*alpha <= p*n:
                assert 2*weights >= p*n
            samples += 1
    return samples


if __name__ == "__main__":
    print("ordered boxes", double_checks(2))
    print("deletion cases", deletion(4))
