"""Literal walks on two fixed five-sheet actions, standard library only.

Generators are a, y, z from the first port of each cap pair. The edge starting
at i goes to g^{-1}(i) for a left permutation g. The three given generators
are involutions. Columns are ordered by generator and then starting sheet.
"""
from itertools import product

SHEETS = range(5)
EDGES = range(15)
ZERO = (0,) * 15
UNIT = tuple((i, ZERO) for i in SHEETS)
BLOCK = (-1, 2, 1, -3, 4, 3) * 5
COLORS = ("21435", "42513", "15432")
TREE = {0, 2, 5, 7}
C = (2, 3, 4, 5, 3, 4)
ALIGN = ("21435", "21543", "34125")


def generator(k, encoding):
    perm = [int(c) - 1 for c in encoding]
    assert all(i == perm[perm[i]] for i in SHEETS)
    return tuple((perm[i], tuple(int(j == 5*k+i) for j in EDGES)) for i in SHEETS)


def ends(path):
    return "".join(str(j + 1) for j, _ in path)


def walk(*paths):
    result = UNIT
    for step in paths:
        result = tuple((step[j][0], tuple(c + d for c, d in zip(row, step[j][1])))
                       for j, row in result)
    return result


def reverse(path):
    result = [None] * 5
    for i, (j, row) in enumerate(path):
        result[j] = i, tuple(-x for x in row)
    return tuple(result)


def power(path, k):
    base = reverse(path) if k < 0 else path
    return walk(*([base] * abs(k)))


def presentation(word, colors):
    """Return all lifted relator rows without any coefficient reduction."""
    upper = [generator(k, c) for k, c in enumerate(colors)]
    arcs = [v for x in upper for v in (x, reverse(x))]
    names = list(range(6))
    paths = [UNIT] * 6
    crossings, cores = [], []
    for letter in word:
        i = abs(letter) - 1
        a, b = arcs[i:i+2]
        cores.append(walk(a, b))
        if letter > 0:
            u, v, over = names[i], names[i+1], b
            arcs[i:i+2] = b, walk(reverse(b), a, b)
        else:
            u, v, over = names[i+1], names[i], reverse(a)
            arcs[i:i+2] = walk(a, b, reverse(a)), a
        paths[u] = walk(paths[u], over)
        names[i], names[i+1] = names[i+1], names[i]
        crossings.append((u, v, 1 if letter > 0 else -1))

    travel, sign, raw = [], [0] * 6, UNIT
    s = 0
    for _ in range(3):
        t = names[names.index(s) ^ 1]
        travel.extend((s, t))
        sign[s], sign[t] = 1, -1
        raw = walk(raw, paths[s], reverse(paths[t]))
        s = t ^ 1
    assert s == 0 and sorted(travel) == list(range(6))
    writhe = sum(e * sign[u] * sign[v] for u, v, e in crossings)
    m = upper[0]
    longitude = walk(power(m, -writhe), raw)
    assert ends(longitude) == ends(m)
    rels = [walk(arcs[i], arcs[i+1]) for i in (0, 2, 4)]
    rels.append(walk(m, power(longitude, 15)))
    assert all(ends(v) == "12345" for v in rels)
    rows = [row for rel in rels for _, row in rel]
    for row in rows:
        boundary = [0] * 5
        for j, n in enumerate(row):
            boundary[j % 5] -= n
            boundary[upper[j // 5][j % 5][0]] += n
        assert boundary == [0]*5
    return rows, cores, travel, writhe


def rank(rows, p):
    """Small prime-field matrix rank, for the lifted relator rows only."""
    basis = {}
    for row in rows:
        v = [x % p for x in row]
        for j, a in enumerate(v):
            if not a:
                continue
            if j not in basis:
                basis[j] = [(x * pow(a, -1, p)) % p for x in v]
                break
            v[:] = [(x - a*y) % p for x, y in zip(v, basis[j])]
    return len(basis)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def defect_at(rows, p):
    """Unit elimination mod p². Remaining rows divided by p impose the obstruction."""
    a = [list(r) for r in rows]
    for j in range(len(rows[0])):
        i = next((i for i, r in enumerate(a) if r[j] % p), None)
        if i is None:
            continue
        pivot = a.pop(i)
        inv = pow(pivot[j], -1, p*p)
        for r in a:
            k = r[j] * inv
            r[:] = [(x - k*y) % (p*p) for x, y in zip(r, pivot)]
    assert not any(x % p for r in a for x in r)
    assert len(a) + rank(rows, p) == len(rows)
    return rank([[x // p for x in r] for r in a], p)


def reduced(rows, tree=TREE):
    return [tuple(x % 4 for j, x in enumerate(row) if j not in tree) for row in rows]


def digits(x):
    return "".join(map(str, x))


def linear_test(rows, colors=COLORS, tree=TREE):
    """Gauge-fixed binary cochains. Compare the dimensions over all three fields."""
    reached = {0}
    for _ in range(4):
        for i in tree:
            edge = {i % 5, int(colors[i // 5][i % 5]) - 1}
            if edge & reached:
                reached |= edge
    assert len(tree) == 4 and len(reached) == 5
    matrix = reduced(rows, tree)
    binary = [z for z in product(range(2), repeat=11)
              if all(dot(row, z) % 2 == 0 for row in matrix)]
    betti = [11 - rank(rows, p) for p in (2, 3, 5)]
    assert len(binary) == 2 ** betti[0]
    liftable = {}
    for z in binary:
        candidates = (tuple(x + 2*y for x, y in zip(z, t))
                      for t in product(range(2), repeat=11))
        lift = next((v for v in candidates if all(dot(row, v) % 4 == 0 for row in matrix)), None)
        if lift is not None:
            liftable[digits(z)] = digits(lift)
    defect = betti[0] - (len(liftable).bit_length() - 1)
    assert len(liftable) == 2 ** (betti[0] - defect)
    assert defect == defect_at(rows, 2)
    return betti, list(map(digits, binary)), liftable, defect


def torus_example():
    for e in (-1, 59):
        middle = (-3,) if e == -1 else (3,) * 59
        word = BLOCK[:15] + middle + BLOCK[16:]
        rows, cores, travel, writhe = presentation(word, COLORS)
        assert travel == [0, 3, 2, 5, 4, 1]
        assert writhe == 9 - e and ends(cores[15]) == "42513"
        betti, binary, lifts, defect = linear_test(rows)
        assert betti == [2, 1, 0]
        assert binary == ["00000000000", "01110110111", "10111011101", "11001101010"]
        assert defect == int(e == 59)
        matrix = reduced(rows)
        assert rank([matrix[i-1][:9] for i in (1, 2, 3, 4, 5, 6, 9, 10, 16)], 2) == 9
        print("exponent", e, "crossings", len(word), "writhe", writhe,
              "Betti", betti, "square rank", defect)
        print("kernel", binary, "first lifts", lifts)
        print("rows", *map(digits, matrix))
        if e == -1:
            assert lifts[binary[1]] == "01330132313"
            assert lifts[binary[2]] == "10331031103"
            z = tuple(map(int, binary[1]))
            squared = reduced([row for _, row in power(cores[15], 2)])
            assert [dot(row, z) % 2 for row in squared] == [1, 0, 1, 1, 1]
        else:
            total = [sum(matrix[i][j] for i in (12, 13, 17, 19)) % 4 for j in range(11)]
            assert digits(total) == "00020220022"
            assert dot(total, tuple(map(int, binary[1]))) % 4 == 2
            assert lifts[binary[3]] == "11221123012"


def alignment():
    """The three slots in the previously published oriented class comparison."""
    for i in range(3):
        for change in (0, 60, 120):
            if change == 0 and i:
                continue
            values = [30, 3, 5]
            values[i] += change
            d, p, q = values
            word = C + (-1,) + (2,)*d + (1,) + (1,)*p + (2,)*q + tuple(-j for j in reversed(C))
            rows, cores, travel, writhe = presentation(word, ALIGN)
            assert travel == [0, 5, 4, 3, 2, 1] and writhe == d+p+q
            assert [ends(cores[j]) for j in (7, 8+d, 8+d+p)] == ["43215", "12453", "43521"]
            betti, binary, lifts, defect = linear_test(rows, ALIGN, {0, 2, 7, 10})
            assert betti == [2, 2, 1] and defect == 1 + int(p == 63)
            ternary = defect_at(rows, 3)
            assert ternary == (2 if d != 30 else 0 if p == 63 else 1)
            print("alignment", values, "Betti", betti, "square rank", defect,
                  "mod-three obstruction", ternary)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    torus_example()
    alignment()
