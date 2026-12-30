"""Check when some genuinely new split parity is 1, by direct substitution.

Edge words are evaluated on the independent bits b_1,...,b_m,r_0.
All singletons, original crossings and zero are free. The x coordinates
would also involve the independent x_0 so cannot occur as edge parities.
"""

from functools import cache
from itertools import product
from math import factorial


def partitions(pivots):
    """A block ends at a crossing never used as a pivot."""
    out = []
    start = 0
    for j in range(len(pivots) + 1):
        if j and pivots[j - 1] == "R":
            continue
        if j < len(pivots) and pivots[j] == "L":
            continue
        if j > start:
            out.append(((1 << j) - 1) ^ ((1 << start) - 1))
        start = j
    if len(pivots) > start:
        out.append(((1 << len(pivots)) - 1) ^ ((1 << start) - 1))
    return out


def check(m):
    sides = [1 << i for i in range(m)]
    crossings = [(1 << m) ^ ((1 << j) - 1) for j in range(m + 1)]
    free = set(crossings + sides + [0])
    full = (1 << m) - 1

    @cache
    def truth(mask):
        return sum(((x & mask).bit_count() % 2) << x for x in range(1 << m))

    @cache
    def predicted(block):
        if block.bit_count() <= 1:
            return 0
        if block.bit_count() == 2:
            return truth(block)
        return sum(int(bool(x & block)) << x for x in range(1 << m))

    @cache
    def validate(blocks, seen):
        actual = {b: 0 for b in blocks}
        span = {0}
        for mask in seen:
            assert 0 < mask <= full
            block, = (b for b in blocks if mask & b)
            actual[block] |= truth(mask)
            span |= {x ^ mask for x in span}
        for block in blocks:
            assert predicted(block) == actual[block]
        rank = sum(t if t >= 3 else t - 1 for t in map(int.bit_count, blocks))
        assert len(span) == 1 << rank

    def visit(todo, words, seen, order):
        if not todo:
            validate(groups, frozenset(seen))
            if m == 6 and pivots == "RRRBLL" and order == (3, 2, 4, 1, 5, 0):
                prefix = 0
                for index in order[1:]:
                    prefix ^= sides[index]
                    if prefix.bit_count() >= 2:
                        assert {prefix, prefix ^ sides[3]} <= seen
                assert sides[1] ^ sides[0] in seen
                witness.append(len(seen))
            return 1
        count = 0
        for i in todo:
            pivot = pivots[i]
            if pivot == "L" and i - 1 in todo:
                continue
            if pivot == "R" and i + 1 in todo:
                continue
            # Store pairs of formal edge masks, then read by substitution.
            r, b = 3 << i, 1 << i
            new = []
            report = seen.copy()
            for cross, side in words:
                if (side & b if pivot == "B" else cross & (1 << (i + (pivot == "R")))):
                    cross ^= r
                    side ^= b
                new.append((cross, side))
                val = 0
                while cross:
                    low = cross & -cross
                    val ^= crossings[low.bit_length() - 1]
                    cross ^= low
                if val not in free:
                    report.add(val)
                if side not in free:
                    report.add(side)
            count += visit(todo - {i}, new, report, order + (i,))
        return count

    words = [(1 << j, 0) for j in range(m + 1)] + [(0, b) for b in sides]
    total = 0
    witness = []
    for types in product("LRB", repeat=m):
        pivots = "".join(types)
        if "RL" in pivots:
            continue
        groups = tuple(partitions(pivots))
        assert sum(groups) == full
        total += visit(set(range(m)), words, set(), ())
    assert total >= factorial(m)  # All side pivots commute.
    if m == 6:
        assert witness == [13], witness
    print(f"triangles={m} block tests passed on {total} orders")


if __name__ == "__main__":
    for length in range(1, 7):
        check(length)
