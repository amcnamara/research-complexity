"""Small, exact tests for the two column bounds and the binary controls."""
from itertools import combinations, product
from math import gcd


def rank(rows):
    """Integer row reduction, preserving real rank."""
    pivot = {}
    for row in rows:
        a = list(row)
        for i in range(len(a)):
            if not a[i]:
                continue
            if i not in pivot:
                pivot[i] = a
                break
            b = pivot[i]
            a = [b[i] * u - a[i] * v for u, v in zip(a, b, strict=True)]
            scale = gcd(*a)
            if scale:
                a = [v // scale for v in a]
    return len(pivot)


def minus(a, b):
    return [x - y for x, y in zip(a, b, strict=True)]


def reshape(a, q):
    return [a[i:i + q] for i in range(0, len(a), q)]


def add(a, b):
    return [x + y for x, y in zip(a, b, strict=True)]


def outer(u, v):
    return [x * y for x in u for y in v]


def unit(m, i):
    return [int(i == j) for j in range(m)]


def data(q):
    # P_s is the simplest permitted permuted triangular matrix.
    m = q * q
    x = [2 ** i for i in range(q)]
    h = 100 * (2 * q * m ** q * max(x)) ** (2 * q)
    groups = []
    for s in range(m):
        a, j = divmod(s, q)
        rows = [a] + [k for k in range(q) if k != a]
        cols = [k for k in range(q) if k != j] + [j]
        p = [0] * m
        for i, k in zip(rows, cols):
            p[i * q + k] = 1
        r = [0] * m
        for k in range(q):
            assert h % x[k] == 0
            r[k * q + k] = h ** (s + 1) * (s + 1) ** k // x[k]
        e = unit(m, s)
        group = []
        for b, c in product(range(2), repeat=2):
            w = add(p, e) if b else p
            l = add(r, e) if c else r
            l = [-(-1) ** (b + c) * val for val in l]
            assert rank(reshape(w, q)) == rank(reshape(l, q)) == q
            group.append((w, l))
        groups.append(group)
    return groups


def all_masks():
    # q = 2. Enumerate every mask, not just the correlated quadruples.
    q, m = 2, 4
    groups = data(q)
    terms = [outer(w, [-v for v in l]) for block in groups for w, l in block]
    expected = {sum((1 << (4 * s)) * 15 for s in range(m) if mask >> s & 1)
                for mask in range(1 << m)}
    actual, repeated = set(), set()
    current = [0] * (m * m)
    prev = 0
    for t in range(1 << len(terms)):
        mask = t ^ (t >> 1)
        if t:
            toggle = mask ^ prev
            term = terms[toggle.bit_length() - 1]
            current = (add if mask & toggle else minus)(current, term)
        prev = mask
        if any(current[i * m + j] for i in range(m) for j in range(m) if i % q != j % q):
            continue
        actual.add(mask)
        assert current == [int(i == j and (mask >> (4 * i)) & 1)
                           for i in range(m) for j in range(m)]
        if all(current[i * m + i] == current[(i + 1) * (m + 1)] for i in (0, 2)):
            repeated.add(mask)
    assert actual == expected and len(repeated) == 4
    print("masks / literal / repeated", 1 << len(terms), len(actual), len(repeated))


def check_quadruples():
    q, m = 3, 9
    groups = data(q)
    x, y = [2 ** i for i in range(q)], [2 ** (q * i) for i in range(q)]
    count = 0
    for s, group in enumerate(groups):
        for d in product((-1, 0, 1), repeat=4):
            mat = [0] * (m * m)
            for sign, (w, l) in zip(d, group):
                mat = minus(mat, [sign * val for val in outer(w, l)])
            aligned = all(mat[i * m + j] == 0 for i in range(m) for j in range(m)
                          if i % q != j % q)
            assert aligned == (len(set(d)) == 1)
            b = [mat[i * m + s] for i in range(m)]
            if s % q != s // q and d[3] != d[1]:
                assert rank(reshape(b, q)) >= q - 1
            count += 1

    def read(left, matrix):
        return [sum(left[i] * matrix[i * q + j] for i in range(q)) for j in range(q)]

    # All mixed c choices at the input in the full-spark assertion.
    independent = 0
    for cells in combinations(range(m), q):
        for choices in product((0, 1), repeat=q):
            assert rank([read(x, groups[s][c][1]) for s, c in zip(cells, choices)]) == q
            independent += 1
    # Mark first slot at (s,0,0) for every s. Double centering on the
    # zero and singleton masks isolates q by q blocks, one per s.
    total = 0
    for group in groups:
        w, l = group[0]
        block = reshape(outer(read(y, w), read(x, l)), q)
        for i in range(q):
            block[i][i] = 0
        total += rank(block)
    assert total == q * m
    print("quadruple differences / mixed bases / centered off rank", count, independent, total)


def repeated_marks():
    # q=t=p=2. Each independent gate reads one negative X_aj and reaches
    # option (i,j) in (16). The two copies have mask A_ia. Contract on
    # the basis (1,A_11,...,A_22), whose evaluations have full rank.
    def block(z):
        k = [[0] * 5 for _ in range(5)]
        for i, bit in enumerate(z, 1):
            c = 2 ** (i - 1)
            if bit == 1:  # (1-B_i) A_i
                k[0][i] += c
                k[i][i] -= c
            elif bit == 2:  # -B_i (1-A_i)
                k[i][0] -= c
                k[i][i] += c
        return k

    hist = {}
    for marks in product(range(3), repeat=8):
        a, b = block(marks[:4]), block(marks[4:])
        # Literal blocks are diagonal by construction. In the Hadamard
        # basis the two diagonal blocks are (a+b)/2, off ones (a-b)/2.
        diag = 2 * rank([add(u, v) for u, v in zip(a, b)])
        off = 2 * rank([minus(u, v) for u, v in zip(a, b)])
        assert diag <= rank(a) + rank(b) + off
        assert diag <= sum(bool(x) for x in marks) + off
        hist[off] = hist.get(off, 0) + 1
    assert hist[0] == 3 ** 4 and sum(hist.values()) == 3 ** 8
    print("repeated maps, dense basis, off rank histogram", dict(sorted(hist.items())))


def layers():
    # For all split graphs with three independent labels and two options
    # check the necessary affine image test for all first translations.
    n = 5
    sets = list(range(1 << n))
    count = 0
    for cross in product(range(2), repeat=6):
        edges = [(3, 4)] + [(i, j + 3) for i in range(3) for j in range(2)
                            if cross[j * 3 + i]]
        good = [s for s in sets if all(not (s >> i & 1 and s >> j & 1) for i, j in edges)]
        neighbors = [sum(1 << j for j in range(n) if (i, j) in edges or (j, i) in edges)
                     for i in range(n)]
        for i in range(n):
            base = [s for s in good if not s >> i & 1]
            top = [s ^ (1 << i) for s in good if s >> i & 1]
            for t in base:
                if t & ~neighbors[i] or not all((t | s) in base for s in top):
                    continue
                image = {t | s for s in top}
                b = int(0 in image)
                coeff = [int((1 << j) in image) - b for j in range(n)]
                affine = all(b + sum(coeff[j] for j in range(n) if s >> j & 1)
                             == int(s in image) for s in base)
                if t == 0:
                    expected = all((s & neighbors[i]).bit_count() <= 1 for s in base)
                elif t.bit_count() == 1:
                    j = t.bit_length() - 1
                    expected = (neighbors[i] | (1 << i)) == (neighbors[j] | t)
                else:
                    expected = False
                assert affine == expected
                count += 1
    print("feasible translations checked for affine image", count)


if __name__ == "__main__":
    all_masks()
    check_quadruples()
    repeated_marks()
    layers()
