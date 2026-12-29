"""Child-pair counting with collisions. Test target remapping before maximizing the size."""
from functools import lru_cache
from itertools import product


def spaces(bits):
    return [tuple(i for i in range(2**bits) if s >> i & 1)
            for s in range(1, 2**(2**bits), 2)
            if all(s >> (x ^ y) & 1 for x, y in product(range(2**bits), repeat=2)
                   if (s >> x & s >> y) & 1)]


def dot(x, y):
    return (x & y).bit_count() & 1


@lru_cache(None)
def boxes(space, key):
    # Ignore correlations inside a bucket. Test each new functional separately.
    return [tuple(x for x in range(8)
                  if all(any((x ^ y) >> b & 1 == 0 for y in cell) for b in range(3)))
            for value in (0, 1) if (cell := [y for y in space if dot(y, key) == value])]


@lru_cache(None)
def remap(x, y, tests):
    words = [a + 8*b for a in x for b in y]
    if not all(any(not dot(v, e) for v in words) for e in tests):
        return (0,)*8
    return tuple(sum(1 << (a+2*b) for a in {dot(u, k) for u in x}
                     for b in {dot(v, k) for v in y}) for k in range(8))


def run():
    subspaces = spaces(3)
    small = [s for s in subspaces if len(s) <= 2]
    # The three two-bit coordinate projections expose all overflows at rank one.
    for x in subspaces:
        assert (len(x) > 2) == any(len({a & k for a in x}) > 2 for k in (3, 5, 6))
    checks = changed = lost = nonzero = 0
    for left, right, tests in product(small, small, ((), (9, 18, 36), (10, 20, 33),
                                                     (15, 27), (63,), (7, 49), (3, 12, 48))):
        exact = [(a, b) for a in left for b in right
                 if all(not dot(a + 8*b, e) for e in tests)]
        final = [15]*8
        first = []
        for k in range(8):
            estimates = [0]*8
            for x, y in product(boxes(left, k), boxes(right, k)):
                for j, mask in enumerate(remap(x, y, tests)):
                    estimates[j] |= mask
            final = [s & t for s, t in zip(final, estimates)]
            if k == 0:
                first = estimates
        for j in range(8):
            assert final[j] == sum(1 << n for n in {dot(a, j)+2*dot(b, j) for a, b in exact})
        assert max(m.bit_count() for m in final) == len(exact)
        assert len(exact).bit_count() == 1
        nonzero += len(exact) > 1
        lost += min(m.bit_count() for m in final) < len(exact)
        changed += final != first
        checks += 1
    print("spaces", len(subspaces), "merges", checks, "positive dimension", nonzero,
          "bad single destination", lost, "corrected collisions", changed)
    assert lost and changed


if __name__ == "__main__":
    run()
