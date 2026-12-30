"""Exact, small structural checks. Run with python3 -B checks.py."""
from fractions import Fraction
from itertools import combinations, permutations, product


def tr(a):
    return [list(row) for row in zip(*a)]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def sub(a, b):
    return [[x - y for x, y in zip(r, s, strict=True)]
            for r, s in zip(a, b, strict=True)]


def scale(d, a):
    return [[k * x for x in row] for k, row in zip(d, a, strict=True)]


def mul(a, b):
    bt = tr(b)
    return [[sum(x * y for x, y in zip(row, col, strict=True))
             for col in bt] for row in a]


def block(a, rows, cols):
    return [[a[i][j] for j in cols] for i in rows]


def rank(rows):
    if not rows:
        return 0
    rows = [list(row) for row in rows]
    h = 0
    for j in range(len(rows[0])):
        k = next((i for i in range(h, len(rows)) if rows[i][j]), None)
        if k is None:
            continue
        rows[h], rows[k] = rows[k], rows[h]
        for i in range(h + 1, len(rows)):
            x, y = rows[h][j], rows[i][j]
            rows[i] = [x * b - y * a for a, b in zip(rows[h], rows[i])]
        h += 1
    return h


def inverse(a):
    n = len(a)
    rows = [[Fraction(x) for x in r + s] for r, s in zip(a, eye(n))]
    for j in range(n):
        k = next(k for k in range(j, n) if rows[k][j])
        rows[j], rows[k] = rows[k], rows[j]
        rows[j] = [x / rows[j][j] for x in rows[j]]
        for i in range(n):
            if i != j:
                rows[i] = [x - rows[i][j] * y for x, y in zip(rows[i], rows[j])]
    b = [r[n:] for r in rows]
    assert mul(a, b) == eye(n)
    return b


def orders():
    # Left labels 0,1 and right labels 2,3. Only named prefix pairs.
    def bits(order):
        return [int(order.index(i) < order.index(j))
                for i in range(2) for j in (2, 3)]

    def score(a, x, prefix):
        total = 100
        for k, val in enumerate(x):
            i, j = k // 2, 2 + k % 2
            total += val * (int(i in prefix and j in prefix)
                            - int((j if a[k] else i) in prefix))
        return total

    count = 0
    for order, other in product(permutations(range(4)), repeat=2):
        a, b = bits(order), bits(other)
        for x in eye(4) + [[3, 4, 1, 8]]:
            for j in (2, 3):
                k = other.index(j)
                diff = score(a, x, other[:k]) - score(a, x, other[:k + 1])
                assert diff == sum((a[i] - b[i]) * x[i] for i in (j - 2, j))
                count += 1
    print("ordered prefix differences", count)


def products():
    # Data coordinates in (9), with exactly the named selector and flag.
    # Check cross-price variations without any search for extremal words.
    rows = list(product(range(2), repeat=3))
    arrays = [list(a) for a in combinations(rows, 2) if rank(a) == 2]
    c = [[1, 1, 0], [0, 1, 1]]
    x = [[2, 2, 5], [4, 3, 2], [2, 5, 1]]
    dx = [[1, -1, 4], [0, 2, 0], [1, 2, -1]]

    def difference(a, b, price, i, j):
        penalty = 100 * sum((v - u) ** 2 for u, v in zip(a[i], b[i]))
        no_flag = 100 - penalty
        with_flag = (no_flag + mul(mul([b[i]], price), tr([c[j]]))[0][0]
                     - mul(mul([a[i]], price), tr([c[j]]))[0][0])
        return no_flag - with_flag

    hits = 0
    for a in arrays:
        slopes = [[u * v for u in ai for v in cj] for ai in a for cj in c]
        assert rank(slopes) == 4
        if all(rank(slopes + eye(9)[i:i + 2]) == 4 + min(9 - i, 2)
               for i in range(9)):
            hits += 1
        for b in arrays:
            pred = mul(mul(sub(a, b), dx), tr(c))
            for i, j in product(range(2), repeat=2):
                assert (difference(a, b, x, i, j)
                        - difference(a, b, sub(x, dx), i, j)) == pred[i][j]
    assert hits
    print("compensated variations, arrays avoiding adjacent raw coordinates",
          len(arrays) ** 2 * 4, hits)


def orientations():
    n = [[0, 0, 0, 0, 0], [1, 0, 0, 0, 0], [-1, 1, 0, 0, 0],
         [0, 1, -1, 0, 0], [3, -2, 0, 2, 0]]
    size = len(n)
    count = 0
    for mask in product(range(2), repeat=size):
        np = tr(scale(mask, tr(n)))
        v = mul(inverse(sub(eye(size), np)), n)
        flipped = scale([1 - 2 * a for a in mask], v)
        for b in product(range(2), repeat=size):
            i = [k for k in range(size) if b[k]]
            j = [k for k in range(size) if not b[k]]
            assert rank(block(n, i, j)) == rank(block(flipped, i, j))
            count += 1
    print("oriented crossing ranks", count)


def split_data():
    # q=2, p=3. This small test uses all six invertible binary columns.
    # The asymptotic distance and union bound constants are not assumed.
    cols = [list(c) for c in product(range(2), repeat=4) if rank(reshape(c)) == 2]
    w = tr(cols)
    m = len(cols)
    assert m == 6 and all(rank(cols[:i] + cols[i + 1:]) == 4 for i in range(m))
    u = [-3, 1, -3, 1, 1, 1]
    assert mul(w, tr([u])) == [[0]] * 4
    extension = scale([-1] * 4, w)
    for e in eye(m):
        if rank(extension + [e]) > len(extension):
            extension.append(e)
    inv = inverse(extension)
    b = [1, 0, 0, 1, 0, 0]
    for s in range(1, 2 * m + 3):
        l = sub(inv, [[-s * a * c for c in b] for a in u])
        if rank(l) == m and all(rank(reshape(row)) == 2 for row in l):
            break
    else:
        raise AssertionError("no simultaneous perturbation")
    assert mul(w, l) == scale([-1] * 4, eye(m)[:4])
    assert all(x.denominator == 1 for row in l for x in row)
    return w, [[int(x) for x in row] for row in l]


def reshape(row):
    return [row[i:i + 2] for i in range(0, len(row), 2)]


def dual(n, c, word):
    d = [0] * len(c)
    for i in reversed(range(len(c))):
        d[i] = word[i] * (c[i] + sum(n[j][i] * d[j] for j in range(i + 1, len(c))))
    return d


def sweep(n, raw, word):
    # F = raw + N Sigma F in the selected price coordinates
    f = [list(r) for r in raw]
    for i in range(len(n)):
        for j in range(i):
            if word[j] and n[i][j]:
                f[i] = [x + n[i][j] * y for x, y in zip(f[i], f[j])]
    return f


def repeated(a):
    return all(a[i][j] == (a[i // 2 * 2][j // 2 * 2] if i % 2 == j % 2 else 0)
               for i in range(len(a)) for j in range(len(a[0])))


def control():
    w, l = split_data()
    r, m = len(w), len(l)
    g = r + m
    n = [[0] * g for _ in range(m)] + [
        [-x for x in row] + [-int(h < j) for h in range(r)]
        for j, row in enumerate(w)]
    c = [1] * g
    ids = list(range(g))
    assert sum(rank(block(n, ids[k:], ids[:k])) for k in ids) >= 2 * r
    records, good = [], 0
    for mask in product(range(2), repeat=m):
        base = mask + (0,) * r
        # Actual prices in (17), and all strict continuations.
        a = 1 + max(sum(map(abs, row)) for row in l)
        x = [sum(row) + 2 * (2 * b - 1) * a for row, b in zip(l, mask)]
        z = [row[0] for row in mul(w, [[max(0, i)] for i in x])]
        for bumps in [[0] * r, [-1] * r] + [
                [2 * int(i == j) - 1 for j in range(r)] for i in range(r)]:
            gaps = sweep(n, [[i] for i in x + [b + u for b, u in zip(z, bumps)]],
                         mask + tuple(int(u > 0) for u in bumps))
            assert [row[0] > 0 for row in gaps] == list(mask) + [u > 0 for u in bumps]
            assert all((row[0] == 0) == (not any(bumps)) for row in gaps[m:])
        d0 = dual(n, c, base)
        q = tr([[x - y for x, y in zip(dual(n, c, mask + tuple(e)), d0)]
                for e in eye(r)])
        assert q == scale([-b for b in mask], tr(w)) + eye(r)
        ntq = mul(tr(n), q)
        # Check the common minor on every named open continuation.
        for top in eye(r) + [[0] * r]:
            word = mask + tuple(top)
            f = sweep(n, eye(g), word)
            j = sub(q, scale(word, ntq))
            assert mul(tr(f), j) == q
            assert j[:m] == [[0] * r] * m and rank(j[m:]) == rank(f[m:]) == r
        # The last pass is the baseline.
        assert f[m:] == tr(q)
        # Differentiate along the box. Both slots at each late tie vanish.
        dz = mul(w, scale(mask, l))
        d = sweep(n, l + dz, base)
        assert d[m:] == [[0] * m] * r
        h = scale(base, d)
        u, v = h + sub(h, d), sub(ntq, q) + q
        assert all(not any(a) or not any(b) for a, b in zip(u, v))
        for i, bit in enumerate(mask):
            assert rank(reshape(u[i if bit else i + g])) == 2
            assert rank(reshape(v[i + g if bit else i])) == 2
        records.append((u, v, scale([-1] * r, dz)))
        # All blocks of size at most two on every mask avoiding their raw rows.
        blocks = list(combinations(ids, 2)) + list(combinations(ids, 1))
        if not all(rank(f[m:] + [eye(g)[i] for i in block_ids]) == r + len(block_ids)
                   for block_ids in blocks):
            continue
        good += 1
        active = scale(base, f)
        for b in blocks:
            rest = [i for i in ids if i not in b]
            incoming = mul(block(n, b, rest), [active[i] for i in rest])
            assert sum(i >= m for i in b) <= rank(incoming)
        assert sum(sum(i >= m for i in ids[k:k + 2]) for k in ids) == 2 * r
    assert good
    for (u, _, a), (_, v, b) in product(records, repeat=2):
        assert mul(tr(v), u) == sub(a, b)
    maps = {tuple(map(tuple, a)) for _, _, a in records}
    num_repeated = sum(repeated(a) for a in maps)
    assert len(maps) == 2 ** m and 2 <= num_repeated <= 2 ** (m // 2)
    print("masks, crossed identities, block tests by mask, repeated maps",
          len(maps), len(maps) ** 2, good, num_repeated)


if __name__ == "__main__":
    # At a tie of [x]+ - [-x]+ a formal all-off word gives the wrong slope.
    assert [mul([dual([[0, 0], [0, 0]], [1, -1], word)], [[1], [-1]])[0][0]
            for word in [(1, 0), (0, 1), (0, 0)]] == [1, 1, 0]
    orders()
    products()
    orientations()
    control()
