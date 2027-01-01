"""Exact witness checks on the supplied lifts. Run without optimization."""

from fractions import Fraction as F
from itertools import combinations, product


def sublists(entries, limit):
    for length in range(limit + 1):
        yield from map(frozenset, combinations(entries, length))


def slacks(pairs, z, v, u, t):
    k = len(pairs)
    size = sum(x + y for x, y in pairs)
    total = sum(z)
    cells = {}
    for i, ((x, y), mass) in enumerate(zip(pairs, z, strict=True)):
        cells.update({(i, j): a for j, a in enumerate(
            (mass, x - mass, y - mass, 1 - x - y + mass))})
    return cells | {
        "Av": v + F(1, 4) - size, "Au": u + F(1, 4) - size, "cap": 4*k-v-u,
        "V": v-total, "U": u-total, "lo": t, "hi": 1-t,
        "left": v+t-F(3, 2)*total, "right": u+1-t-F(3, 2)*total,
    }


def tight(table):
    assert min(table.values()) >= 0
    return frozenset(j for j, a in table.items() if a == 0)


def facet_checks(k):
    e = F(1, 32*k)
    small = [(2*e, 2*e)]*k
    mid = [(F(1, 2), F(1, 2))]*k
    z = [F(1, 4)]*k
    high = F(3*k, 2)
    half = F(1, 2)
    checked = set()

    def only(key, *data):
        assert tight(slacks(*data)) == {key}
        checked.add(key)

    for i, j in product(range(k), range(4)):
        mass, a, b, _ = (F(int(h != j), 3) for h in range(4))
        pairs, zz = mid.copy(), z.copy()
        pairs[i], zz[i] = (a + mass, b + mass), mass
        only((i, j), pairs, zz, high, high, half)
    for key, t in (("lo", 0), ("hi", 1)):
        only(key, mid, z, high, high, t)
    only("cap", mid, z, 2*k, 2*k, half)
    only("Av", mid, z, k-F(1, 4), high, half)
    only("Au", mid, z, high, k-F(1, 4), half)
    total = k*e
    only("V", small, [e]*k, total, 1, half)
    only("U", small, [e]*k, 1, total, half)
    only("left", small, [e]*k, 5*total/4, 1, total/4)
    only("right", small, [e]*k, 1, 5*total/4, 1-total/4)
    assert len(checked) == 4*k + 9
    return len(checked)


def patch_checks(k):
    e = F(1, 128*k)
    pairs = [(4*e, 4*e)]*k
    small = F(1, 16)
    count = 0
    for v, u, t in ((0, small, F(1, 2)), (0, small, 1), (small, 0, 0),
                    (small, 0, F(1, 2)), (0, 0, F(1, 2))):
        zeros = tight(slacks(pairs, [0]*k, v, u, t))
        for forced in sublists(zeros, k):
            mass = [0]*k
            if {"V", "U"} & forced:
                free = [i for i in range(k) if (i, 0) not in forced]
                assert free
                mass[free[0]] = e
            # Both heights positive and all visible aggregate and box bounds strict.
            assert forced <= tight(slacks(pairs, mass, v or e, u or e, t))
            count += 1

    for t, marker in ((0, {"lo", "V"}), (1, {"hi", "U"})):
        zeros = tight(slacks(pairs, [0]*k, 0, 0, t))
        assert marker <= zeros
        for forced in sublists(zeros, 2):
            if forced == marker:
                continue
            mass = [0]*k
            free = [i for i in range(k) if (i, 0) not in forced]
            mass[free[0]] = e
            near, height = (3*e/2, 0) if {"lo", "hi"} & forced else (e, e/2)
            data = (near, e, height) if t == 0 else (e, near, 1-height)
            assert forced <= tight(slacks(pairs, mass, *data))
            count += 1
    return count


def polar_checks(q, r):
    # All matchings of a given size are equivalent under coordinate permutations.
    blocks = [(2*i, 2*i+1) for i in range(r)] + [(j,) for j in range(2*r, q)]
    literals = list(product(range(q), (-1, 1)))
    states = {(block, w): {(i, a) for i, a in zip(block, w, strict=True)}
              for block in blocks for w in product((-1, 1), repeat=len(block))}
    assert len(states) == 2*q
    for word in product((-1, 1), repeat=q):
        rows = [states[block, tuple(word[i] for i in block)] for block in blocks]
        assert len(rows) == q-r
        for i, a in literals:
            assert sum((i, a) in row for row in rows) == int(a == word[i])
    count = 0
    for forced in sublists(states, q-r-1):
        # The proposed midpoint uses two opposite literals from an untouched block.
        active = set().union(*(states[j] for j in forced))
        assert any((i, 1) not in active and (i, -1) not in active for i in range(q))
        count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    sizes = (3, 4, 6, 10)
    print("facet witnesses", sum(map(facet_checks, sizes)))
    print("patch perturbations", sum(map(patch_checks, sizes)))
    print("short polar lists", sum(polar_checks(q, r) for q in range(2, 8)
                                   for r in range(q//2+1)))
