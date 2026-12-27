"""Try malformed squares, cross pairs and matched columns without a size promise."""
from itertools import product, permutations
from math import factorial


def squares():
    checks = tight = partial = 0
    for n, limit in [(1, 4), (2, 4), (3, 3)]:
        # Product neighborhoods in role zero and role one encoded separately.
        all_masks = list(product(range(1 << n), repeat=2))
        full = (1 << n)-1
        for m in range(limit+1):
            for block in product(all_masks, repeat=m):
                good = []
                for i in range(n):
                    slot = 1 << i
                    left = right = 0
                    ok = True
                    for l, r in block:
                        if l & slot:
                            ok &= l == slot
                            left |= r
                        if r & slot:
                            ok &= r == slot
                            right |= l
                    if ok and left == full == right:
                        good.append(slot)
                need = set(product(good, repeat=2))
                assert need <= set(block)
                assert len(good)**2 <= m
                if len(need) == m:
                    assert set(block) == need and len(set(block)) == m
                    tight += 1
                partial += 0 < len(good) < n
                checks += 1
    # Without the right endpoint ownership test, two products can cover
    # the entire two-by-two square. Left ownership still holds.
    bad = [(1, 3), (2, 3)]
    for i in (1, 2):
        assert all(l == i for l, r in bad if l & i)
        assert all(any(l & i and r & j for l, r in bad) for j in (1, 2))
        assert any(r != i for l, r in bad if r & i)
    print("square tables", checks, "tight", tight, "partial", partial)


def crosses():
    checks = 0
    for n, m, limit in [(1, 1, 3), (1, 2, 3), (2, 2, 3)]:
        masks = list(product(range(1 << n), range(1 << m)))
        for k in range(limit+1):
            for block in product(masks, repeat=k):
                # Each cross root may independently lack a private star.
                possible = []
                for i, (l, r) in enumerate(block):
                    if l.bit_count() == r.bit_count() == 1:
                        if sum(bool(u & l and v & r) for u, v in block) == 1:
                            possible.append((i, l, r))
                for left, right in masks:
                    for flags in range(1 << k):
                        hits = [(l, r) for i, l, r in possible
                                if l & left and r & right and flags >> i & 1]
                        assert len(set(hits)) == len(hits)
                        x, y = left.bit_count(), right.bit_count()
                        assert len(hits) <= x*y
                        if len(hits) == x*y:
                            assert set(hits) == {(1 << a, 1 << b) for a in range(n)
                                                 for b in range(m)
                                                 if left >> a & 1 and right >> b & 1}
                        checks += 1
    print("cross tables with flags", checks)


def row_ok(rows, i):
    for j in range(len(rows)):
        if i != j and not (rows[i] < rows[j] or rows[i] > rows[j]):
            return False
        if (i in rows[j]) != (i == j or rows[i] < rows[j]):
            return False
    return True


def orders():
    checked = 0
    for n in range(1, 5):
        words = range(n)
        valid = {tuple(frozenset(j for j in words if perm[j] <= perm[i]) for i in words)
                 for perm in permutations(words)}
        assert len(valid) == factorial(n)
        for mask in range(1 << (n*n)):
            rows = tuple(frozenset(j for j in words if mask >> (i*n+j) & 1) for i in words)
            assert all(row_ok(rows, i) for i in words) == (rows in valid)
            checked += 1
    print("matched incidence tables", checked)


if __name__ == "__main__":
    squares()
    crosses()
    orders()
