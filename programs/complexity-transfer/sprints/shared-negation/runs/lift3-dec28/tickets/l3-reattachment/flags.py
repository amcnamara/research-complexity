"""Finite controls on fixed binary flag tables after contraction.

The bit order is three early pivots, the last pivot, the closing row,
the control row, three late graph fields, then the fresh bit. Zeros
between the control and late fields and unrelated leading pivots are
omitted. These are checks on the structural examples only.
"""
from itertools import combinations, product

A, LAST, C, B, FRESH = 8, 16, 32, 64, 512
GROUP = range(1, 8)
NAMES = (0,) + tuple(1 << i for i in range(10))
# For the seven nonzero forms in order, one nonzero graph lift each.
PIVOTS = (2, 1, 3, 3, 5, 6, 3)


def graph(u):
    v = (u >> 1) | (((u ^ (u >> 1)) & 1) << 2)
    return u | (v << 6)


def bit(x, j):
    return (x & j).bit_count() % 2


def observation(x, j):
    return bit(x, j), bit(x >> 6, j)


def projected(x, shear):
    return x ^ (shear if x & C else 0)


def basis_value(name, z, wrong_rank):
    """Center pivot values for the name, with its chosen auxiliary list."""
    if wrong_rank:
        if bool(z & 1) != bool(name & LAST):
            return None
        name ^= A if z & 2 else 0
    return graph(name & 7) ^ (A | C if name & A else 0)


def symbol_flags(symbol):
    return int(symbol == 0), int(symbol == 1)


def vote(positions):
    """Each channel is sent three times. Missing positions have no flags."""
    return tuple(int(sum(v[t] for v in positions) >= 2) for t in range(2))


def join(wrong_rank, repaired, silent):
    """Return the table at the center and the count of bad raw rows."""
    rows, mismatches = {}, 0
    mask = 31 if wrong_rank else 15
    for name, z in product(NAMES, range(4)):
        base = name & mask  # center aliases later unit names to zero
        center = basis_value(base, z, wrong_rank)
        if center is None:
            continue
        lift = ((LAST if z & 1 else 0) ^ (A if z & 2 else 0)) if wrong_rank else 0
        assert ((center ^ lift ^ base) & mask) == 0
        expected = center ^ (B if center & A and not repaired else 0)
        decoded = center & (A | C)
        for j, u in zip(GROUP, PIVOTS):
            shear = graph(u)
            unaligned = center ^ (shear if center & A else 0)
            assert projected(unaligned, shear) == center
            assert projected(unaligned ^ base ^ lift, shear) & mask == 0
            assert unaligned & C == center & C  # raw label and z coincide
            assert unaligned == graph(unaligned & 7) ^ (center & (A | C))
            # A translated name requesting this known center image has
            # a zero-auxiliary solution at each sender.
            reply = center if repaired else unaligned
            q = center if repaired else base ^ lift
            assert projected(reply ^ q, shear) & mask == 0
            for side, offset in enumerate((0, 6)):
                sent = symbol_flags(observation(reply, j)[side])
                for lost in range(4):
                    inputs = [(0, 0) if i == lost else sent for i in range(3)]
                    assert vote(inputs) == symbol_flags(observation(expected, j)[side])
                signs = vote([(0, 0) if silent and i == 1 and j == 1 else sent
                              for i in range(3)])
                if j in (1, 2, 4) and signs[1]:
                    decoded |= j << offset
        assert decoded == expected
        if center != decoded:
            mismatches += 1
            assert decoded != graph(decoded & 7) ^ (decoded & (A | C))
        if wrong_rank:
            rows[name, z] = decoded
        else:
            # Repeat the V low bit in the new position only, retaining
            # every genuine old field. Use a three-copy bit code here.
            # Sender j's copy is its linear observation on the V group.
            rows[name, z] = center ^ (FRESH if decoded & B else 0)
    assert all(any((name, z) in rows for z in range(4)) for name in NAMES)
    return rows, mismatches


def read_sum(rows, rhs):
    """Impose auxiliary zero after the full sum, allowing cancellations."""
    sums = {(0, 0)}
    for e in [0] + [t for t in NAMES[1:] if rhs & t]:
        sums = {(x ^ rows[e, c], zz ^ c)
                for x, zz in sums for c in range(4) if (e, c) in rows}
    values = {x for x, zz in sums if zz == 0}
    assert len(values) <= 1
    return next(iter(values), None)


def increment(rows, column, wrong_rank):
    result = {}
    check = C if wrong_rank else LAST
    for name, z in product(NAMES, range(4)):
        lift = ((LAST if z & 1 else 0) ^ (C if z & 2 else 0)) if wrong_rank else 0
        # In the increment start at the extended name and add a
        # correction. Auxiliary values must sum to zero.
        seen = set()
        for delta in (0, column):
            rhs = lift ^ delta
            terms = [name, 0] + [e for e in NAMES[1:] if rhs & e]
            sums = {(0, 0)}
            for e in terms:
                sums = {(x ^ rows[e, c], zz ^ c)
                        for x, zz in sums for c in range(4) if (e, c) in rows}
            for x, zz in sums:
                y = x ^ delta
                if zz == 0 and not ((y ^ name ^ lift) & check):
                    assert not ((y ^ name ^ lift) & (2 * check - 1))
                    seen.add(y)
        assert len(seen) <= 1
        if seen:
            result[name, z] = seen.pop()
    assert all(any((name, z) in result for z in range(4)) for name in NAMES)
    return result


def decisions():
    # With zero columns the skipped admission cannot supply name LAST.
    for u in PIVOTS:
        for i in range(16):
            word = graph(i & 7) ^ (A | C if i & A else 0)
            assert projected(word, graph(u)) & LAST == 0
    # A fixed graph control including the single fresh copy on demands.
    for j, u in zip(GROUP, PIVOTS):
        assert u and observation(graph(u), j) == observation(B, j)
    cases = 0
    for wrong_rank, repaired, silent in product((True, False), repeat=3):
        if silent and not wrong_rank:
            continue
        rows, errors = join(wrong_rank, repaired, silent)
        assert bool(errors) == (not repaired)
        if wrong_rank and not repaired:
            assert rows[LAST, 3] == A | C | B
        mark = A | C | LAST | B | (0 if wrong_rank else FRESH)
        for positive in (False, True):
            col = LAST ^ ((B | (0 if wrong_rank else FRESH)) if positive else 0)
            out = increment(rows, col, wrong_rank)
            # An early zero test on each term would wrongly suppress
            # the auxiliary cancellation needed for the changed list.
            if wrong_rank:
                assert (C, 0) not in out and (C, 2) in out
            accepts = read_sum(out, mark) == mark
            if repaired:
                assert accepts == positive
            elif wrong_rank:
                assert accepts != positive  # this branch alone on the false guess
            else:
                assert not accepts         # actual unique slot on either input
            cases += 1
    print(cases, "final branch checks, including both signs and translated controls")


def capacity():
    # Each ordered pair of independent coordinates projects the 3-bit
    # ambient prefix onto two bits. The missing coordinate spans its kernel.
    views = tuple(combinations(range(3), 2))
    count = 0
    for menu in range(8):
        for x in GROUP:
            killed = True
            covered = False
            for i, (a, b) in enumerate(views):
                if not ((menu >> i) & 1):
                    continue
                kernel = 1 << (3 - a - b)
                killed &= not bit(kernel, x)
                image = {(v >> a & 1, v >> b & 1)
                         for v in range(8) if not bit(v, x)}
                assert (len(image) == 4) == bool(bit(kernel, x))
                covered |= len(image) == 4
            assert covered != killed
            count += 1
    print(count, "fixed menu / hyperplane checks")


if __name__ == "__main__":
    decisions()
    capacity()
