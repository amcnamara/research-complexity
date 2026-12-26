"""Finite checks of (3)-(7) and (9)-(11). Run with python3 -B checks.py."""

from itertools import product
from math import ceil, comb, log
from random import Random


def words(n):
    return product((0, 1), repeat=n)


def drop(marks):
    walk = peak = 0
    bad = []
    for i, marked in enumerate(marks):
        walk += 2 if marked else -1
        peak = max(peak, walk)
        if marked:
            bad.append(i)
    k = (peak + 1) // 2
    assert k <= len(bad)
    return bad[:k]


def prefixes():
    cases = 0
    for n in range(11):
        count = 0
        for marks in words(n):
            omitted = drop(marks)
            count += 7 ** marks.count(0) * 2 ** len(omitted)
            demand = 0
            for marked in reversed(marks):
                demand = max(0, demand + (2 if marked else -1))
            assert (demand + 1) // 2 == len(omitted)
            balance = 0
            for i, marked in enumerate(marks):
                if i not in omitted:
                    balance += -2 if marked else 1
                assert balance >= 0
            cases += 1
        assert count <= 2 * 8**n
    print("mark strings", cases)


def merge():
    # Bit j of a truth table is the answer at word j. The high input
    # bit selects a face. No order is imposed on the two face circuits.
    def tables(n):
        return [t for t in range(1 << (1 << n))
                if all(not (t >> x & 1) or (t >> (x | (1 << i)) & 1)
                       for x in range(1 << n) for i in range(n))]

    whole, parts = tables(3), tables(2)
    cases = drops = 0
    for lo, hi, z, w in product(whole, whole, parts, parts):
        face_table = z | (w << 4)
        if lo & ~face_table or face_table & ~hi:
            continue
        merged = z | ((z | w) << 4)
        assert merged in whole and not (lo & ~merged or merged & ~hi)
        cases += 1
        drops += int(bool(z & ~w))
    print("merges", cases, "with unordered or reversed faces", drops)


def faces(n, fixed):
    groups = {}
    for x in words(n):
        groups.setdefault(tuple(x[i] for i in fixed), []).append(x)
    assert len(groups) == 2 ** len(fixed)
    return groups.values()


def check_cutoffs(low, high, bound):
    assert max(low) <= bound <= min(high)
    for t in (bound - 1, bound, bound + 1):
        chosen = low if bound < t else high
        assert all((score >= t) == (bound >= t) for score in chosen)


def small_blocks():
    rng = Random(267)
    r, n = 32, 5
    pivots = [(rng.randrange(r), rng.randrange(r)) for _ in range(n)]
    # Trial positions with zero weight can use either representation.
    trials = choices = faces_checked = ties = 0
    sizes = set()
    for j in range(160):
        blocks, mass, sampled = [], [], []
        for i, (row, col) in enumerate(pivots):
            coeff = {(rng.randrange(r), rng.randrange(r)): rng.randint(-7, 7)
                     for _ in range(rng.randrange(20))}
            if i < j % (n + 1):
                coeff[row, col] = (-1)**(j+i) * 1000
            block = [(a == row, b == col, w) for (a, b), w in coeff.items()]
            blocks.append(block)
            rows, cols = [0]*r, [0]*r
            for (a, b), w in coeff.items():
                rows[a] += abs(w)
                cols[b] += abs(w)
            W = sum(rows)
            samples = [a+b for a in rows for b in cols]
            assert sum(samples) == 64*W
            assert sum(2*z > W for z in samples) <= 128
            choices += len(samples)
            mass.append(W)
            sampled.append(rows[row] + cols[col])
        order = sorted(range(n), key=lambda i: -mass[i])
        fixed = [order[h] for h in drop([2*sampled[i] > mass[i] for i in order])]
        sizes.add(len(fixed))
        diff = sum(sampled[i]-mass[i] for i in range(n) if i not in fixed)
        assert diff <= 0
        for group in faces(n, fixed):
            low, high = [], []
            u = l = 0
            for i, block in enumerate(blocks):
                for row, col, w in block:
                    if i in fixed:
                        u += w * (group[0][i] and row)
                        l += w * (group[0][i] and row)
                    else:
                        u += w * (row if w >= 0 else not col)
                        l += w * (not col if w >= 0 else row)
            assert u-l == diff
            ties += int(u == l)
            for x in group:
                m = p = 0
                for i, block in enumerate(blocks):
                    for row, col, w in block:
                        lo, hi = x[i] and row, x[i] or not col
                        a, b = ((lo, lo) if i in fixed else
                                (lo, hi) if w >= 0 else (hi, lo))
                        assert lo <= a <= hi and lo <= b <= hi
                        m += w*a
                        p += w*b
                low.append(m)
                high.append(p)
                trials += 1
            check_cutoffs(low, high, u)
            faces_checked += 1
    assert sizes == set(range(n+1)) and ties
    print("row/column choices", choices, "signed trials", trials,
          "faces", faces_checked, "equal bounds", ties)


def moments():
    cases = outcomes = 0
    for n in range(6):
        signs = list(product((-1, 1), repeat=n))
        for vector in product(range(-2, 3), repeat=n):
            v = sum(a*a for a in vector)
            squares = [sum(a*e for a, e in zip(vector, eps))**2 for eps in signs]
            assert sum(squares) == v * 2**n
            fourth = sum(z*z for z in squares)
            assert fourth == (3*v*v - 2*sum(a**4 for a in vector)) * 2**n
            assert 16 * sum(4*z >= v for z in squares) >= 3 * 2**n
            cases += 1
            outcomes += len(squares)
    print("coefficient vectors", cases, "signed sums", outcomes)


def wide_blocks():
    rng = Random(2503)
    n, r, k, q = 4, 64, 2, 128
    assert q*comb(n, k+1)*(4*r+8*n)**(k+1) < (r*r)**(k+1)
    m = ceil((16/3) * log(2*q))
    pivots = [(rng.randrange(r), rng.randrange(r)) for _ in range(n)]
    tests = []
    for test in range(q):
        w = {}
        for i, (row, col) in enumerate(pivots):
            # Force some test-specific marked faces and unmarked nonzero pivots.
            if test == 0:
                continue
            for _ in range(24):
                w[i, rng.randrange(r), rng.randrange(r)] = rng.randint(-9, 9)
            if (test+i) % n < test % (k+1):
                w[i, row, col] = (-1)**i * 100
            else:
                w[i, row, col] = (-1)**i
        tests.append(w)
    # Only the union of the nonzero supports needs to be sampled.
    keys = sorted(set().union(*tests))
    free = [p for p in keys if p[1] != pivots[p[0]][0] and p[2] != pivots[p[0]][1]]
    fillings = [{p: rng.randrange(2) for p in free} for _ in range(m)]
    used = set()
    faces_checked = trials = nonzero = 0
    for w in tests:
        mass, var = [0]*n, [0]*n
        v, known, other = [0]*n, 0, {}
        for (i, a, b), weight in w.items():
            row, col = pivots[i]
            mass[i] += weight**2
            if (a, b) == (row, col):
                v[i] = weight
            elif a == row:
                known += weight
            elif b != col:
                var[i] += weight**2
                other[i, a, b] = weight
        marked = tuple(i for i in range(n)
                       if 2*var[i] < mass[i] or 8*n*v[i]**2 > mass[i])
        assert len(marked) <= k
        width = sum(abs(v[i]) for i in range(n) if i not in marked)
        variance = sum(var)
        assert 4*width**2 <= variance
        nonzero += bool(width)
        for pair, filling in enumerate(fillings):
            a = sum(filling[p]*z for p, z in other.items())
            b = sum(other.values()) - a
            if 4*(a-b)**2 >= variance:
                break
        else:
            raise AssertionError("no successful pair in the selected sample")
        a, b = sorted((a, b))
        for group in faces(n, marked):
            used.add((pair, marked, tuple(group[0][i] for i in marked)))
            base = [known + sum(z*t for z, t in zip(v, x)) for x in group]
            assert max(base) - min(base) == width
            check_cutoffs([t+a for t in base], [t+b for t in base], max(base)+a)
            faces_checked += 1
            trials += len(group)
    assert len(used) <= m*sum(2**j*comb(n, j) for j in range(k+1))
    assert nonzero and faces_checked > q
    print("wide tests", q, "positive residual width", nonzero,
          "common pairs offered", m, "distinct (pair, face)", len(used),
          "test faces", faces_checked, "inputs", trials)


if __name__ == "__main__":
    prefixes()
    merge()
    small_blocks()
    moments()
    wide_blocks()
