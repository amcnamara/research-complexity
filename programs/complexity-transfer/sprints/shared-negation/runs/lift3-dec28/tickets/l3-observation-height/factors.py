"""Finite checks of the local omission and product projection rules."""
from itertools import product


def omitted(flag, row):
    if flag or row.bit_count() != 2:
        return False
    a, b = (i for i in range(16) if row >> i & 1)
    return (a ^ b) & 1 and (a ^ b).bit_count() >= 2


def detector():
    # All three independent local fields (pair bit, neighbor, selected port).
    tests = 0
    for row in range(1 << 16):
        for flag, port in product(range(2), repeat=2):
            def value(bits, far, raw):
                return 2 * (bits.bit_count() + far) + raw * (not omitted(far, bits))
            before = value(row, flag, port)
            if not omitted(flag, row):
                assert before % 2 == port
            for i in range(16):
                if row >> i & 1:
                    assert value(row ^ (1 << i), flag, port) <= before
                    tests += 1
            for far, raw in ((0, port), (flag, 0)):
                assert value(row, far, raw) <= before
                tests += 1
    # Varying the designated leaf incidence is bit zero. Test every translation.
    for start in range(16):
        for branch in range(1, 8):
            other = start ^ (2 * branch + 1)
            pair = (1 << start) | (1 << other)
            assert omitted(False, pair) and not omitted(True, pair)
        assert not omitted(False, 1 << start)
        assert not omitted(False, (1 << start) | (1 << (start ^ 1)))
        for dummy in (2, 4, 8):
            mask = 15 ^ dummy
            row = sum(1 << (start ^ i) for i in range(16)
                      if i & dummy == 0 and (i & mask).bit_count() % 2 == 0)
            assert row.bit_count() == 4 and not omitted(False, row)
    return tests


def span(rows):
    out = {0}
    for r in rows:
        out |= {x ^ r for x in out}
    return frozenset(out)


def spaces(n):
    # Enumerate subspaces without assuming any proposed factorization.
    found = {frozenset([0])}
    todo = list(found)
    while todo:
        C = todo.pop()
        for x in range(1 << n):
            D = C | {x ^ y for y in C}
            if D not in found:
                found.add(D)
                todo.append(D)
    return found


def components(C, n):
    # Pivot columns on directions projected to n single-bit leaves.
    rows = list(sorted(C))
    start = 0
    for j in range(n):
        k = next((i for i in range(start, len(rows)) if rows[i] >> j & 1), None)
        if k is None:
            continue
        rows[start], rows[k] = rows[k], rows[start]
        for i in range(len(rows)):
            if i != start and rows[i] >> j & 1:
                rows[i] ^= rows[start]
        start += 1
    rows = rows[:start]
    assert span(rows) == C
    parts = {1 << i for i in range(n)}
    for row in rows:
        merged = 0
        for part in list(parts):
            if part & row:
                merged |= part
                parts.remove(part)
        parts.add(merged)
    return parts


def projections(n=5):
    whole = (1 << n) - 1
    affine = checks = cuts = 0
    for C in spaces(n):
        parts = components(C, n)
        # Test every bipartition, including those that break a factor.
        for cut in range(1 << n):
            splits = len({x & cut for x in C}) * len({x & ~cut for x in C}) == len(C)
            assert splits == all(not (p & cut and p & ~cut) for p in parts)
            cuts += 1
        for a in range(1 << n):
            Q = {x ^ a for x in C}
            if a != min(Q):
                continue
            affine += 1
            mandatory = whole
            for x in Q:
                mandatory &= x
            support = 0
            for c in C:
                support |= c
            assert mandatory & support == 0
            for d in (0, 1, 2):
                small = [p for p in parts if len({x & p for x in C}) <= 1 << d]
                exposed = whole ^ sum(small)
                assert exposed & ~support == 0
                for S in range(1 << n):
                    direct = any(x & ~S == 0 for x in Q)
                    aggregate = all(any(x & p & ~S == 0 for x in Q) for p in small)
                    residual = any(x & exposed & ~S == 0 for x in Q)
                    assert direct == (aggregate and residual)
                    checks += 1
            for j in range(n):
                assert bool(mandatory >> j & 1) == all(x >> j & 1 for x in Q)
    return affine, checks, cuts


if __name__ == "__main__":
    print("monotonicity checks", detector())
    print("affine spaces / projection tests / cuts", projections())
