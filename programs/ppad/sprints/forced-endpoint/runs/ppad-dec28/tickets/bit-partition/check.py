"""Exercise only the synthetic products and controls in this ticket. Python 3.12+."""
from itertools import permutations, product
from math import prod


def words(n):
    return list(product((0, 1), repeat=n))


def record(names=(), values=(0,)):
    return tuple(names), tuple(values)


ZERO = record()
ONE = record(values=(1,))


def copy(i):
    return record((i,), (0, 1))


def binary(i, j, values):
    return record((i, j), values)


def pack(k, records):
    """Arity, one-based names and table entries, all padded to fixed widths."""
    m = len(records)
    out = ""
    for names, table in records:
        assert len(set(names)) == len(names) <= k
        assert all(0 <= i < m for i in names)
        assert len(table) == 2 ** len(names) and set(table) <= {0, 1}
        out += format(len(names), f"0{k.bit_length()}b")
        for i in list(names) + [-1] * (k - len(names)):
            out += format(i + 1, f"0{m.bit_length()}b")
        out += "".join(map(str, table)).ljust(2**k, "0")
    assert len(out) == m * (k.bit_length() + k * m.bit_length() + 2**k)
    return out


def unpack(k, m, string):
    def read(width):
        nonlocal string
        bits, string = string[:width], string[width:]
        assert len(bits) == width
        return int(bits, 2)

    records = []
    for _ in range(m):
        arity = read(k.bit_length())
        names = [read(m.bit_length()) - 1 for _ in range(k)]
        table = [read(1) for _ in range(2**k)]
        assert arity <= k and all(i == -1 for i in names[arity:])
        assert not any(table[2**arity:])
        records.append(record(names[:arity], table[:2**arity]))
    assert not string
    return records


def entries(k, records):
    """Evaluate the decoded records on every vertex, including unused ones."""
    m = len(records)
    bits = pack(k, records)
    decoded = unpack(k, m, bits)
    assert decoded == records

    def lookup(a, names, table):
        j = 0
        for i in names:
            j = 2 * j + a[i]
        return table[j]

    return bits, {a: tuple(lookup(a, *r) for r in decoded) for a in words(m)}


def inspect(succ, pred, expected):
    s = (0,) * len(next(iter(succ)))
    assert pred[s] == s != succ[s] and pred[succ[s]] == s
    edges = {(a, b) for a, b in succ.items() if pred[b] == a}
    assert edges == expected
    answers = {a for a in succ if a != s and ((pred[succ[a]] == a) != (succ[pred[a]] == a))}
    assert answers == ({a for a, _ in edges} ^ {b for _, b in edges}) - {s}
    colours = {a[0] for a in answers}
    assert colours
    signed = sum(b[0] - a[0] for a, b in edges)
    if len(colours) == 1:
        assert signed in colours
    return answers


def unary_row(x, flip=0):
    n = len(x)
    shifted = [copy(1 + (i - 1) % n) for i in range(n)]
    return [record((1,), (flip, 1 - flip))] + [ONE] * n + shifted + [
        ZERO if bit else wire for bit, wire in zip(x, shifted)
    ]


def unary_column(y, flip=0):
    n = len(y)
    q = [copy(1 + n + b * n + i) for i, b in enumerate(y)]
    return [q[0] if flip else ZERO] + q + [ZERO] * (2 * n)


def binary_row(x, flip):
    return [record((1,), (flip, 1 - flip)), ONE] + [
        binary(1, 2 + i, (0, 0, bit, 0)) for i, bit in enumerate(x)
    ]


def binary_column(y, flip):
    tag = binary(0, 1, (0, flip, 0, 1 - flip))
    return [binary(0, 1, (0, flip, 0, 0)), tag] + [
        record((2 + i,), (0, bit)) for i, bit in enumerate(y)
    ]


def rank_mod_two(rows):
    pivots = {}
    for row in rows:
        v = int("".join(map(str, row)), 2)
        while v:
            i = v.bit_length()
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    return len(pivots)


def test_product(k, n, flip):
    inputs = words(n)
    row, col = (unary_row, unary_column) if k == 1 else (binary_row, binary_column)
    left = {x: entries(k, row(x, flip)) for x in inputs}
    right = {y: entries(k, col(y, flip)) for y in inputs}
    m = 3 * n + 1 if k == 1 else n + 2
    for side in (left, right):
        strings = [bits for bits, _ in side.values()]
        assert len(set(strings)) == 2**n
        if k == 2:
            assert sum(len(set(pos)) == 2 for pos in zip(*strings)) == n
    s = (0,) * m
    u = (flip,) + ((1,) * n + (0,) * (2 * n) if k == 1 else (1,) + (0,) * n)
    D = []
    for x, (_, succ) in left.items():
        v = (1 - flip,) + ((1,) * (2 * n) + tuple(1 - a for a in x) if k == 1 else (1,) + x)
        colours = []
        for y, (_, pred) in right.items():
            disjoint = prod(1 - a * b for a, b in zip(x, y))
            expected = {(s, u), (u, v)} if disjoint else {(s, u)}
            answers = inspect(succ, pred, expected)
            assert answers == {v if disjoint else u}
            colours.append(next(iter(answers))[0] ^ flip)
        D.append(colours)
    assert rank_mod_two(D) == 2**n
    assert rank_mod_two([[1 - b for b in row] for row in D]) == 2**n - 1
    return 4**n, 4**n * 2**m


def test_labels(n):
    s = (0,) * (n + 3)
    rows = 0
    seen = set()
    promised = {}
    for b, x in product((0, 1), words(n)):
        _, succ = entries(1, [record(values=(b,)), ONE] + [record(values=(i,)) for i in x]
                          + [copy(n + 2)])
        u = (b, 1) + x + (0,)
        for z in (None, 0, 1):
            pred_records = [ZERO] * (n + 3)
            expected = {(s, u)}
            if z is not None:
                pred_records[-1] = copy(n + 2)
                if z:
                    pred_records[0] = copy(n + 2)
                a = (z, 0) + (0,) * n + (1,)
                v = (b, 1) + x + (1,)
                expected.add((a, v))
            _, pred = entries(1, pred_records)
            answers = inspect(succ, pred, expected)
            assert u in answers
            if z is None or b == z:
                promised[rows, z] = answers
            if z is None:
                assert answers == {u} and u not in seen
                seen.add(u)
            else:
                assert len(answers) == 3 and {a[0] for a in answers} == {b, z}
        rows += 1
    assert len(seen) == rows == 2 ** (n + 1)
    if n in (1, 2):
        compare_supports(rows, promised)
    return 3 * rows


def compare_supports(rows, promised):
    # Only the promised cells restrict a full Cartesian rectangle.
    totals = dict(free=0, vertex=0, colour_only=0, forbidden=0)
    for row_mask, col_mask in product(range(1, 1 << rows), range(1, 8)):
        cells = [answers for (i, z), answers in promised.items()
                 if row_mask >> i & 1 and col_mask >> (2 if z is None else z) & 1]
        if not cells:
            totals["free"] += 1
            continue
        colours = {a[0] for answers in cells for a in answers}
        names = set.intersection(*cells)
        if names:
            assert len(colours) == 1
            totals["vertex"] += 1
        elif len(colours) == 1:
            totals["colour_only"] += 1
        else:
            totals["forbidden"] += 1
    assert all(totals.values())
    print("rectangle types", rows, totals)


def test_boundary():
    # A length-three path for which the affine third answer would be isolated.
    _, succ = entries(2, [copy(1), binary(1, 2, (0, 1, 0, 0)), binary(1, 2, (1, 0, 0, 0))])
    _, pred = entries(2, [ZERO, copy(0), copy(1)])
    s, u, v, missing, w = words(3)[:5]
    assert inspect(succ, pred, {(s, u), (u, v), (v, w)}) == {w}
    assert missing == tuple(i ^ j for i, j in zip(u, v))
    assert pred[succ[missing]] != missing and succ[pred[missing]] != missing
    assert missing[0] != w[0]


def test_join(n):
    """Use that the printed P records are constant zero outside t."""
    zero = (0,) * n
    indices = range(n)
    unit = [tuple(int(i == j) for j in indices) for i in indices]
    s = (0,) * (4 * n + 1)
    rows = {("sets", x): unary_row(x) + [ZERO] * n for x in words(n)}
    cols = {("sets", y): unary_column(y) + [ZERO] * n for y in words(n)}
    for i, j in product(indices, repeat=2):
        rows["probe", (i, j)] = (
            [copy(1 + i)] + [record(values=(z,)) for z in unit[i]] + [ZERO] * (2 * n)
            + [copy(1 + i) if k == j else ZERO for k in indices]
        )
    for perm in permutations(indices):
        cols["permutation", perm] = (
            [ZERO] + [copy(1 + 3 * n + perm[k]) for k in indices] + [ZERO] * (3 * n)
        )

    def read(records):
        checked = unpack(1, len(s), pack(1, records))
        assert checked == records
        return lambda a: tuple(table[a[names[0]]] if names else table[0] for names, table in checked)

    for records in cols.values():
        assert records[0] == ZERO and records[1 + n:] == [ZERO] * (3 * n)
    candidates = [(0,) + t + 3 * zero for t in words(n)]
    matrix = []
    for (row, arg), records in rows.items():
        S = read(records)
        if row == "sets":
            u = (0,) + (1,) * n + 3 * zero
            v = (1,) * (1 + 2 * n) + tuple(1 - a for a in arg) + zero
        else:
            i, j = arg
            u = (0,) + unit[i] + 3 * zero
            v = (1,) + unit[i] + 2 * zero + unit[j]
        assert S(s) == u and S(u) == v
        row_bits = []
        for (col, val), data in cols.items():
            P = read(data)
            assert P(s) == P(u) == s
            red = False
            if row == col == "sets":
                red = not any(a and b for a, b in zip(arg, val))
            elif row == "probe" and col == "permutation":
                red = val[i] == j
            tails = {a for a in candidates if P(S(a)) == a}
            assert tails == ({s, u} if red else {s})
            row_bits.append(int(u in tails))
        matrix.append(tuple(row_bits))
    assert len(set(matrix)) == len(rows)
    assert len(set(zip(*matrix))) == len(cols)
    return len(rows), len(cols)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for k, limit in ((1, 3), (2, 5)):
        counts = [test_product(k, n, flip) for n in range(1, limit + 1) for flip in (0, 1)]
        print("locality", k, "pairs", sum(a for a, _ in counts),
              "vertices", sum(b for _, b in counts))
    print("three-column pairs", sum(test_labels(n) for n in range(1, 6)))
    for n in (3, 4, 5):
        print("joined product", n, "distinct rows and columns", test_join(n))
    test_boundary()
    print("nonlinear control passed")
