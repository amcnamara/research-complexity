"""Exact finite replay for paired selectors, using a common integer denominator."""
from itertools import product


def words(m, weight):
    return product(range(weight + 1), repeat=m)


def envelope(w, x, y):
    return tuple(u + v - w for u in x for v in y)


def caps(x, y):
    m = len(x)
    return min(sum(min(m * u, sum(y)) for u in x),
               sum(min(m * v, sum(x)) for v in y))


def worlds(m, weight):
    for side, fixed, free in product((0, 1), words(m, 1), words(m, weight)):
        pinned = tuple(a * weight for a in fixed)
        x, y = (free, pinned) if side else (pinned, free)
        # Evaluate using the selected side, separately from the lift bounds.
        target = tuple(u * v for u in (free if side else fixed)
                       for v in (fixed if side else free))
        assert sum(target) == caps(x, y)
        yield envelope(weight, x, y), target


def face_test():
    count = 0
    for m, denom in [(1, 6), (2, 4)]:
        for w in range(denom + 1):
            for (l, a), (r, b) in product(worlds(m, w), worlds(m, denom - w)):
                forced = tuple(max(0, u, v, u + v) for u, v in zip(l, r))
                assert forced == tuple(u + v for u, v in zip(a, b))
                assert sum(forced) == sum(a) + sum(b)
                count += 1
    return count


def inactive_test():
    count = 0
    for p, m in [(1, 1), (2, 1), (3, 2)]:
        tests = list(product(product((0, 1), words(m, 1)), repeat=p))
        for s, x, y in product(words(p, 1), words(m, 1), words(m, 1)):
            square = 1 - sum(s) + 2 * sum(s[i] * s[j] for j in range(p)
                                           for i in range(j))
            if sum(s) == 1:
                continue
            assert square >= 1
            for test in tests:
                loss = sum(s[j] * (q[a] + (1 - 2*q[a]) * (x, y)[side][a])
                           for j, (side, q) in enumerate(test) for a in range(m))
                assert square + loss >= 1
                count += 1
    return count


def missing_test():
    # One bit. Omit any one of the subset cuts. All weights are 2/(2k).
    count = 0
    for k in range(1, 7):
        masks = list(words(k, 1))
        for missing in masks:
            terms = [2 * q - 1 for q in missing]  # pinned value 2q, free value 1
            z = sum(missing) - 1
            assert all(sum(c * u for c, u in zip(terms, mask)) <= z
                       for mask in masks if mask != missing)
            totals = [q for q in missing]
            totals[0] -= 1
            assert sum(totals) == z
            assert all(t <= min(2 * q, 1) for t, q in zip(totals, missing))
            assert z < sum(missing)
            count += 1
    # Remove the second-only bound. The weakened point also passes all
    # four ordinary product bounds on the pooled singles.
    x, y, z = (0, 1), (1, 2), 0
    assert max(0, sum(x) + sum(y) - 4) <= z <= min(sum(x), sum(y))
    assert z < x[1]
    return count


if __name__ == "__main__":
    print("paired faces", face_test(), "inactive prices", inactive_test(),
          "omitted cuts", missing_test())
