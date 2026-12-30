"""Finite arithmetic checks for faces.md. No LP or covering oracle."""
from itertools import combinations, product


def pin_tests(m):
    words = list(product(range(2), repeat=m))
    slopes = set()
    counts = [0, 0]
    for a in words:
        # Generator 2 e_{jn} + e_n of the extra parallelotope.
        payoffs = tuple(2 * bit - 1 for bit in a)
        optimizer = tuple(int(s > 0) for s in payoffs)
        assert optimizer == a and all(payoffs)
        slopes.add(optimizer)
        for x in words:
            t = sum(u * v for u, v in zip(a, x))
            pairs = sum(a[j] * a[k] * x[j] * x[k]
                        for j, k in combinations(range(m), 2))
            for h in (0, 1):
                value = -h + sum(u * v * h for u, v in zip(a, x)) - 2 * pairs
                assert value == (-(1 - t) ** 2 if h else -t * (t - 1))
                assert value <= 0
            # One simplex inequality for this column of the product lift.
            # Its multiplier is the column loss, zero on all forbidden crosses.
            if t <= 1:
                assert -value == 1 - t
                counts[t] += 1
    assert len(slopes) == 2**m
    assert counts == [3**m, m * 3**(m - 1)]
    return 2 * len(words)**2, counts[0], counts[1]


def segment_tests(s):
    anchors = [tuple(int(j not in (0, omit)) for j in range(s + 1))
               for omit in range(s + 1)]
    assert len(set(anchors)) == s + 1
    # A face of a cube is specified by fixed coordinates.  A face
    # through two competitors necessarily contains the first anchor.
    for p, q in combinations(anchors[1:], 2):
        assert all(x != y or x == z for x, y, z in zip(p, q, anchors[0]))
    total = 0
    for r in product(range(2), repeat=s + 1):
        lo = max(0, sum(r) - s)
        hi = min(r)
        assert hi == lo == int(all(r))
        u = hi
        for j in range(s + 1):
            rewarded = [k for k in range(1, s + 1) if k != j]
            price = sum(r[k] for k in rewarded) - r[j]
            dual = u + (r[j] - u) + sum(1 - r[k] for k in rewarded)
            assert len(rewarded) - price == dual
            assert (dual == 0) == (r[1:] == anchors[j][1:] and (j != 0 or r[0] == 0))
            if all(r) and not j:
                assert dual == u == 1
            total += 1
    return total


if __name__ == "__main__":
    print("pin evaluations, disjoint cells, singleton cells",
          tuple(map(sum, zip(*(pin_tests(m) for m in range(1, 8))))))
    print("cube certificates", sum(segment_tests(s) for s in range(2, 11)))
