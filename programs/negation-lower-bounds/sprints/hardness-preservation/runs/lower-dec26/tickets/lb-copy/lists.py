"""Exhaust the extension rule on a mixed list and test why J must be fixed."""

from itertools import combinations


def union(sets):
    u = 0
    for t in sets:
        u |= t
    return u


def exercise():
    # Seven input positions. Repeat the first wire, reuse terms across
    # disjunctions, and include both constants. Terms are five-bit masks.
    rows = [(3, 4, 16), (1, 2, 12), (3, 7, 20), (3, 4, 16),
            (2, 12, 20, 31), (0,), ()]
    cube = range(32)
    positions = range(len(rows))
    cases = strict = reductions = 0
    for s in cube:
        residuals = [[a & ~s for a in row] for row in rows]
        single = [union(a for a in row if a.bit_count() == 1) for row in residuals]
        terms = {a for row in rows for a in row}
        # Charge original terms once even if some residuals now coincide.
        long = [a & ~s for a in terms if (a & ~s).bit_count() >= 2]
        active = [sum(1 << i for i, row in enumerate(residuals)
                      if any(a & x == a for a in row)) for x in cube]
        for js in combinations(positions, 3):
            j = sum(1 << i for i in js)
            missed = [union(single[i] for i in js if not p & single[i]) for p in cube]
            for b in range(1, 6):
                count = sum(u.bit_count() >= b for u in missed)
                assert (count << b) <= 32 << len(js)
            for y in cube:
                if y & s:
                    continue
                chosen = [a for a in long if a & y == a]
                z = sum(a.bit_count() for a in chosen)
                outside = active[y] & ~j
                for p, u in enumerate(missed):
                    witness = union(chosen) | (u & y)
                    assert active[y] & j & ~active[p | witness] == 0
                    todo = active[y] & ~active[p | witness]
                    for i in positions:
                        if todo & (1 << i):
                            options = single[i] & y
                            assert options
                            witness |= options & -options
                    price = z + (u & y).bit_count() + outside.bit_count()
                    assert witness & ~y == 0 and witness.bit_count() <= price
                    assert active[y] & ~active[p | witness] == 0
                    strict += witness.bit_count() < price
                    reductions += bool(active[y] & ~active[witness] & j)
                    cases += 1
    assert strict and reductions
    print("list extensions, strict savings, using first mask", cases, strict, reductions)


def adverse():
    # With all pair disjunctions available, choosing one AFTER seeing P can
    # select a disjoint pair whenever there are at least two absent elements.
    pairs = [3, 5, 6, 9, 10, 12]
    fixed = [sum(not a & p for p in range(16)) for a in pairs]
    adaptive = sum(any(not a & p for a in pairs) for p in range(16))
    bound = 2 * 16 // 4  # 2^M (1-density)^b with M=1, b=2
    assert max(fixed) == 4 and bound < adaptive == 11
    print("fixed misses, bound, adaptive misses out of 16", max(fixed), bound, adaptive)


if __name__ == "__main__":
    exercise()
    adverse()
