"""Integer replay of the dyadic count and a fixed family on two actual lifts."""

from itertools import permutations, product


def dyadic(d):
    """Allow each column up to its first hit. Extra unmarked rows can go last."""
    n = 1 << d
    nu = [1 << (d - a.bit_count()) for a in range(n)]  # denominator 3**d
    hit = [[(a & b).bit_count() == 1 for b in range(n)] for a in range(n)]
    largest = 0
    for number, rows in enumerate(permutations(range(n)), start=1):
        by_level = [{} for _ in range(d + 1)]
        marked = set()
        for b in range(n):
            end = next((j for j, a in enumerate(rows) if hit[a][b]), n)
            marked.update((a, b) for a in rows[:end] if not a & b)
            # Disjoint aligned dyadic pieces, removing the rightmost each time.
            while end:
                size = end & -end
                end -= size
                by_level[size.bit_length() - 1].setdefault(end, []).append(b)

        seen = set()
        for k, level in enumerate(by_level):
            left, right = set(), set()
            subtotal = 0
            for j, cols in level.items():
                group = rows[j:j + (1 << k)]
                assert left.isdisjoint(group) and right.isdisjoint(cols)
                left.update(group)
                right.update(cols)
                assert all(not hit[a][b] for a in group for b in cols)
                cells = {(a, b) for a in group for b in cols if not a & b}
                assert cells.isdisjoint(seen)
                seen.update(cells)
                p, q = sum(nu[a] for a in group), sum(nu[b] for b in cols)
                assert len(cells)**5 * 3**d <= 2**d * p**3 * q**2
                subtotal += len(cells)
            assert subtotal**5 * 3**d <= 2**d * (3**d)**5
        assert seen == marked
        largest = max(largest, len(marked))
    assert largest > 2**d  # Reverse hits really are allowed.
    return number, largest


def fixed_switches():
    """Use four data bits, four payload bits, a three-bit register and one spare.

    Take the simplex on the pairs (box vertex, word), projected to their
    translated sums. Add a scalar bounded between zero and the sum of the
    two distinguished simplex coordinates. At both distinguished columns
    take the scalar to be one. Its lower bound is the common source.
    """
    n = 12
    # Q is the image of [0,1]^3. Vectors give the four data singleton entries.
    g = ((0, -1, 1, 1), (1, 0, -1, 0), (1, 0, 0, -1))
    vertices = tuple(product(range(2), repeat=3))
    first = ((0, 0, 0), 2 | (1 << 4) | (1 << 8))
    last = ((1, 1, 1), 1 | (1 << 5) | (1 << 8))
    special = {first, last}
    a, b = 6, len(vertices) * 2**n + 2
    assert a + b <= n**5

    def loss(mask, word, j):
        s = 1 + (mask & word).bit_count() - ((word >> 8) & 7)
        return s * (s - 1) // 2 + (1 - s) * ((word >> (4 + j)) & 1)

    def gap(mask, word, later):
        f = loss(mask, word, 0)
        return 7 * f + loss(mask, word, 1) if later else f

    caps, stops = [], []
    checked = 0
    for i, tag in enumerate((0, 4, 8)):
        for later in (False, True):
            mask = tag | (2 if later else 1)
            unit = 8 if later else 1
            slope = [unit * sum(v[j] for j in range(4) if mask >> j & 1) for v in g]
            assert slope == [(-8 * int(i == j) if later else int(i != j))
                              for j in range(3)]
            beta = [max(0, x) for x in slope] + [max(0, -x) for x in slope]
            (stops if later else caps).append(beta)
            own, other = (last, first) if later else (first, last)
            assert not mask & own[1] and (mask & other[1]).bit_count() == 1
            assert gap(mask, own[1], later) == 1 and gap(mask, other[1], later) == 0
            if later:
                assert loss(mask, own[1], 0) == 0
            for z in vertices:
                slack = z + tuple(1 - t for t in z)
                negative = sum(x * t - min(0, x) for x, t in zip(slope, z))
                assert negative == sum(x * t for x, t in zip(beta, slack))
                if z == own[0]:
                    assert negative == 0
                for word in range(1 << n):
                    # For each simplex generator the extra two slacks sum
                    # to 1 on the two distinguished columns and 0 elsewhere.
                    total = negative + gap(mask, word, later)
                    indicator = int((z, word) in special)
                    coeff = total - indicator
                    assert coeff >= 0
                    if (z, word) == own:
                        assert coeff == 0
                    checked += 1

    # Consecutive tied pairs have demand one. At z=(1,1,1) only lower
    # facets have slack. Every singleton admits a matching support bit.
    for l in range(a):
        assert any((s[l] > 0) == (e[l] > 0) for s, e in zip(caps, stops))
    possibilities = set()
    for count, quarters in enumerate(product(range(5), repeat=3), start=1):
        totals = [0] * a
        for i, q in enumerate(quarters):
            share = [0] * a
            share[(i + 1) % 3], share[(i + 2) % 3] = q, 4 - q
            assert sum(share) == 4
            assert all(0 <= x <= 4 * cap for x, cap in zip(share, caps[i]))
            totals = [x + y for x, y in zip(totals, share)]
        heavy = frozenset(l for l, x in enumerate(totals) if 7 * x > 4)
        assert len(heavy) >= 2
        possibilities.add(heavy)
    assert not set.intersection(*map(set, possibilities))
    return checked, count, sorted(tuple(sorted(s)) for s in possibilities)


if __name__ == "__main__":
    for dimension in (1, 2, 3):
        print("dimension, (orders, maximum marked)", dimension, dyadic(dimension))
    print("generator checks, splits, heavy sets", fixed_switches())
