"""Exact finite checks for the real relation test. Run with Python 3.10+."""

from itertools import combinations, permutations, product
from math import gcd


def rank(rows):
    """Integer elimination preserving rational (and real) rank."""
    pivots = {}
    for row in rows:
        v = list(row)
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in pivots:
                pivots[i] = v
                break
            u = pivots[i]
            v = [u[i] * a - v[i] * b for a, b in zip(v, u, strict=True)]
            scale = gcd(*v)
            if scale > 1:
                v = [a // scale for a in v]
    return len(pivots)


def cube(m):
    return tuple(product((0, 1), repeat=m))


def flatten(a, b):
    return tuple(i * j for i in a for j in b)


def projection(s, x, y):
    return (1,) + s + x + y + (s[0] * s[1],) + flatten(s, x + y) + flatten(x, y)


def base(s, x, y):
    """Scaled pieces of the price base and independent mixed box."""
    active = int(sum(s) == 1)
    off = 1 - active
    z = [off, active]
    for a in projection(s, x, y)[1:-4]:
        z.extend((off * a, off * (1 - a)))
    z.append(off * ((sum(s) - 1) ** 2 - 1))
    for a in s:
        z.append(active * a)
        for b in x + y:
            z.extend((off * a * (1 - b), active * a * b, active * a * (1 - b)))
    for a in flatten(x, y):
        z.extend((a + 1, 2 - a))
    return z


def penalty(w, test):
    s, x, y = w
    return (sum(s) - 1) ** 2 + sum(
        s[j] * sum(u != v for u, v in zip((x, y)[side], q))
        for j, (side, q) in enumerate(test)
    )


def mixed(w, test):
    s, x, y = w
    return [
        x[a] * y[b] - sum(
            s[j] * (x[a] * q[b] if side else q[a] * y[b])
            for j, (side, q) in enumerate(test)
        )
        for a, b in product(range(2), repeat=2)
    ]


def section_test():
    bank = cube(2)
    zero, one = bank[:2]
    atoms = list(product(bank, repeat=3))
    special = [atoms.index(((1, 0), (1, 0), y)) for y in bank]
    sentinels = [atoms.index(((1, 0), zero, y)) for y in (zero, one)]
    ordinary = [i for i in range(64) if i not in special]
    displayed = [projection(*w) for w in atoms]
    literals = list(zip(*(base(*w) for w in atoms)))

    def rows(adapted):
        for i in ordinary:
            yield [int(k == i) for k in range(64)]
        for i, j in product(special, sentinels):
            yield [int(k in (i, j)) for k in range(64)]
        for r in range(3):
            row = [0] * 64
            for t, i in enumerate(special, start=1):
                a, b = atoms[i][-1]
                # Units of 1/16 inside [0,3].
                row[i] = (16, 16 + 16*a, 16 + 16*b)[r] if adapted else (16, 4*t, t*t)[r]
            yield row

    bad, good = list(rows(False)), list(rows(True))
    assert [[x > 0 for x in r] for r in bad] == [[x > 0 for x in r] for r in good]
    assert all(0 <= a < 48 for table in (bad, good) for row in table for a in row)
    broken = restrictions = 0
    decoder_rows, products = [], []
    c = (-1, 3, -3, 1)

    def evaluate(row):
        return sum(k * row[i] for k, i in zip(c, special))

    for test in product(product(range(2), bank), repeat=2):
        winners = {i for i, w in enumerate(atoms) if not penalty(w, test)}
        assert len(winners) == 8
        z_win = [displayed[i] for i in winners]
        win_rank = rank(z_win)
        assert win_rank == 6
        target = list(zip(*(mixed(w, test) for w in atoms)))
        assert all(row[i] == 0 for row in target for i in winners)

        def available(table):
            return [r for r in table if all(r[i] == 0 for i in winners)]

        # Deleting the ever-positive upper slacks and collapsing equal copies
        # does not change the pre-pool kernel.
        available_bad = available(bad)
        available_good = available(good)
        assert rank(available_good + target) == rank(available_good)
        # Construct one simultaneous decoder on the undoubled good rows.
        for target_row in target:
            coeff = [target_row[i] for i in ordinary] + [0] * 11
            if test[0] == (0, zero):
                t0, t1, t2, _ = [target_row[i] for i in special]
                coeff[-3:] = [3*t0-t1-t2, t2-t0, t1-t0]
            else:
                h = next(i for i, j in enumerate(sentinels) if j not in winners)
                for k, i in enumerate(special):
                    coeff[len(ordinary) + 2*k + h] = target_row[i]
                    coeff[ordinary.index(sentinels[h])] -= target_row[i]
            assert all(not a or row in available_good for a, row in zip(coeff, good))
            # Last three rows are given in sixteenths.
            numerical = [16*a for a in coeff[:-3]] + coeff[-3:]
            assert [sum(a*b for a, b in zip(numerical, column))
                    for column in zip(*good)] == [16*b for b in target_row]
            decoder_rows.append(numerical)
            products.append(target_row)

        all_bad = available_bad + available(literals)
        fails = rank(all_bad + target) != rank(all_bad)
        assert fails == (test[0] == (0, zero))
        if fails:
            assert all(evaluate(row) == 0 for row in all_bad)
            assert [evaluate(row) for row in target] == [-2, 4, 0, 0]
            broken += 1

        # Each ordinary loser has a separate available singleton. Verify all
        # restrictions of the remaining four columns, in both sections.
        for i in ordinary:
            if i not in winners:
                assert all(any(r[i] and sum(r) == 1 for r in t)
                           for t in (available_good, available_bad))
        for size in range(5):
            for subset in combinations(special, size):
                needed = rank(z_win + [displayed[i] for i in subset]) - win_rank
                for table in (available_bad, available_good):
                    assert rank([[r[i] for i in subset] for r in table]) >= needed
                restrictions += 1
    assert (broken, restrictions) == (8, 1024)
    print("64 tests, 1024 special restrictions per section, kernel failures 8 vs 0")
    left, right, pairing = rank(good), rank(decoder_rows), rank(products)
    assert pairing == 2**2 + 2*2*2 and left + right - pairing <= len(good)
    print("Auxiliary rank, decoder rank, pairing rank:", left, right, pairing)


def split_rows(u, v, bit, g, m):
    """Inputs are addresses. bit is the true fixed-bank bit lookup."""
    h = m // 2
    for a in cube(h):
        mask = int(u != a)
        yield mask, mask * (2 + (bit[u + v] - bit[a + v]) * g)
    for c in cube(m - h):
        mask = int(v == c)
        yield mask, mask * (2 + g)


def check_split():
    bank = cube(2)
    count = 0
    for p, s in product(permutations(bank), repeat=2):
        for left, right in ((p, s), (s, p)):
            for i, j in product(range(2), repeat=2):
                bit = {u: w[i] for u, w in zip(bank, left)}
                for uv, y in product(bank, range(4)):
                    g = right[y][j]
                    rows = list(split_rows(uv[:1], uv[1:], bit, g, 2))
                    assert all(0 < value < 4 if mask else value == 0 for mask, value in rows)
                    vals = [value - 2 * mask for mask, value in rows]
                    for q in bank:
                        a, b = q
                        other = (a, 1-b)
                        read = vals[a] + (bit[other] - bit[q]) * vals[2 + 1-b]
                        assert read == (bit[uv] - bit[q]) * g
                        if q == uv:
                            assert rows[a] == rows[2 + 1-b] == (0, 0)
                        count += 1
    print(count, "entry recoveries for all pairs of two-bit permutations")


def check_intersection():
    # For (8) and (9), vary all last-bit-zero left words at m=3.
    bank = cube(3)
    addresses = [x for x in bank if not x[-1]]
    units = [tuple(int(k == i) for k in range(3)) for i in range(3)]
    count = 0
    for perm in permutations(addresses):
        actual = {x: x for x in bank}
        actual.update(zip(addresses, perm))

        def column(x, y):
            for i, j in product(range(3), repeat=2):
                bit = {u: actual[u][i] for u in bank}
                for pair in split_rows(x[:1], x[1:], bit, y[j], 3):
                    yield from pair

        ts, masks, images = [], [], []
        for k, x in enumerate(addresses):
            u = (1-k, k, -1)
            ys = [list(column(x, y)) for y in [bank[0]] + units]
            masks.append([any(row) for row in zip(*ys)])
            ts.append([sum(a * (b - row[0]) for a, b in zip(u, row[1:]))
                       for row in zip(*ys)])
            images.append(flatten(actual[x], u))
        for x, mask in zip(addresses, masks):
            # Parametrize L by the four coefficients of its generators.
            outside = [row for row, inside in zip(zip(*ts), mask) if not inside]
            for i in range(3):
                block = list(zip(*images))[3*i:3*i+3]
                assert rank(outside + block) - rank(outside) == actual[x][i]
                count += 1
    print(count, "mask bit tests on a three-bit bank")


def check_fibers():
    for m, k in ((4, 2), (6, 2), (6, 3), (8, 4), (9, 3)):
        bank = cube(m)
        rows = [[int(y[j:j+k] == pattern) for y in bank]
                for j in range(0, m, k) for pattern in cube(k)]
        assert all(sum(row) * 2**k == len(bank) for row in rows)
        r = rank(rows)
        assert r == 1 + (m // k) * (2**k - 1)
        assert rank(rows + list(zip(*bank))) == r
        units = [1 << (m - 1 - j) for j in range(m)]
        residual = [[row[i] - row[0] - sum(y[j] * (row[u] - row[0])
                     for j, u in enumerate(units)) for i, y in enumerate(bank)]
                    for row in rows]
        assert rank(residual) == r - m - 1
    print("5 block examples attain the predicted residual rank")


if __name__ == "__main__":
    section_test()
    check_split()
    check_intersection()
    check_fibers()
