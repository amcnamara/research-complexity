"""Finite timing checks for the two different executions of a scan square."""
from itertools import accumulate, product
from math import isqrt


def cuts():
    # The smallest starting length minimizes floor(h/8).
    for m in range(1, 65537):
        assert ((m + 15) // 16) // 8 >= m // 128
    for h in range(1, 21):
        b = h // 8
        k = isqrt(isqrt(1 << h))
        # Translate the diagonal to zero. A nonzero difference has its most
        # significant one followed by exactly r bits.
        late = [v for v in range(1 << h) if v.bit_length() <= b]
        assert len(late) == 1 << b
        for v in range(1 << b, 1 << h):
            j = h - v.bit_length() + 1
            assert 1 <= j <= h - b
            assert h - j >= b
        # A group including all late columns first minimizes the early count.
        assert sum(v.bit_length() > b for v in range(k)) == max(0, k - (1 << b))
    print("rounding cases, full column sets", 65536, 20)


def partitions():
    # Test partitions and adaptive selection with synthetic missed classes.
    # Give every stem its own rotated interval of exceptional rows.
    stems = 0
    for m in range(1, 15):
        union = set()
        picked = set()
        cap = 0
        for r in range(1, m + 1):
            width = 1 << r
            limit = max(1, (isqrt(isqrt(width)) - 1) * isqrt(isqrt(isqrt(width))))
            bad = set()
            for prefix in range(1 << (m - r)):
                stems += 1
                start = (3 * prefix + r) % width
                bad.update(prefix * width + (start + i) % width for i in range(limit))
            assert len(bad) * width == limit * (1 << m)
            cap += (1 << (m - r)) * limit
            union.update(bad)
            picked.update(x for x in bad if 1 + x % m == r)
        assert picked <= union and len(union) <= cap
    print("synthetic stem classes", stems)


def walk_checks():
    # An edge is named by its left endpoint. None is a stationary transition.
    paths = splits = strict = discharged = 0
    old = set(range(-2, 2))
    for steps in product((-1, 0, 1), repeat=9):
        paths += 1
        sites = list(accumulate(steps, initial=0))
        edge = [min(x, y) if x != y else None for x, y in zip(sites, sites[1:])]
        owed = old.intersection(edge)
        for j in range(1, 10):
            splits += 1
            before, after = edge[:j], edge[j:]
            # Matching run. Old edges gained by the next cut include all
            # earlier excursions, including the releasing transition.
            enlarged = old.union(e for e in before if e is not None)
            delta = len(enlarged) - len(old)
            later = enlarged.intersection(after)
            assert len(old & later) >= max(0, len(later) - delta)

            # Rejecting run. Only use the initial guarantee on this walk.
            unpaid = owed.difference(before)
            assert unpaid.issubset(after)
            if not unpaid:
                discharged += bool(owed) and not owed.intersection(after)
                continue
            left, right = min(unpaid), max(unpaid) + 1
            x = min(max(sites[j], min(owed)), max(owed) + 1)
            cost = right - left + min(abs(x - left), abs(x - right))
            actual = sum(e in owed for e in after)
            assert len(unpaid) <= cost <= actual
            strict += cost > len(unpaid)
    assert strict and discharged
    print("walks, splits, stronger bounds, fully paid without returns",
          paths, splits, strict, discharged)


if __name__ == "__main__":
    cuts()
    partitions()
    walk_checks()
