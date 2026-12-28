"""Structural checks for the data rows, their cost code and guarded head motion.

The program implements rankings and individual row operations. It does not
generate the fixed interpreter or explore computation histories.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import isqrt
from random import Random

LEFT, STAY, RIGHT = range(3)


def unary(n):
    assert n >= 0
    return "1"*n+"0"


def literal(row):
    src, dst, cells = row
    return unary(src)+unary(dst)+"".join(unary(x) for cell in cells for x in cell)


def table(q, d, alphabet, rows):
    for src, dst, cells in rows:
        assert 0 <= src < q-1 and 0 <= dst < q and len(cells) == d
        assert all(0 <= r < alphabet and 0 <= w < alphabet and 0 <= a <= 2
                   for r, w, a in cells)
    assert q >= 1 and d >= 1 and alphabet >= 3
    return "".join(unary(i) for i in (q, d, alphabet, len(rows)))+"".join(map(literal, rows))


def atom_cost(atom):
    return 3+sum(atom)


@cache
def atoms(B, known_reads=False):
    return tuple((r, w, a) for r in range(1 if known_reads else B+1)
                 for w in range(B+1) for a in range(3) if a != STAY or w == 0)


@cache
def code(K, B, known_reads=False):
    alphabet = atoms(B, known_reads)
    costs = Counter(map(atom_cost, alphabet))
    counts = [{0: 1}]
    for _ in range(K):
        nxt = Counter()
        for w, n in counts[-1].items():
            for c, mass in costs.items():
                nxt[w+c] += n*mass
        counts.append(nxt)
    # Maximize the floor-log rate. Break ties by lower cost.
    best, cost = max(((n.bit_length()-1, w) for w, n in counts[K].items()),
                     key=lambda v: (Fraction(*v), -v[1]))
    assert best > 0
    return best, cost, counts, alphabet


def encode(value, K, B, known_reads=False):
    p, cost, counts, alphabet = code(K, B, known_reads)
    assert 0 <= value < 1 << p
    cells = []
    for t in range(K-1, -1, -1):
        for atom in alphabet:
            n = counts[t].get(cost-atom_cost(atom), 0)
            if value < n:
                cells.append(atom)
                cost -= atom_cost(atom)
                break
            value -= n
        else:
            raise AssertionError
    assert value == cost == 0
    return tuple(cells)


def decode(cells, B, known_reads=False):
    p, cost, counts, alphabet = code(len(cells), B, known_reads)
    value = 0
    for t, cell in zip(reversed(range(len(cells))), cells, strict=True):
        for atom in alphabet:
            if atom == cell:
                cost -= atom_cost(cell)
                break
            value += counts[t].get(cost-atom_cost(atom), 0)
        else:
            raise AssertionError
    assert cost == 0 and value < 1 << p
    return value


def probe(atom, B):
    # The guess has already put the required read at cell two.
    r, w, move = atom
    guard = B+1
    tape = [0, 0, r, 0, guard]
    tape[2] = w
    head = 2+move-1
    assert tape[head] == 0
    distance = 0
    while tape[head] != guard:
        distance += 1
        head += 1
    head -= 2
    found = tape[head]
    tape[head] = 0
    head -= 1
    assert head == 1 and tape == [0, 0, 0, 0, guard]
    return r, found, 3-distance


def digits(i, width):
    return format(i, f"0{width}b") if width else ""


def listed(data, fixed=2):
    b = len(data)
    K, B = max(1, isqrt(isqrt(b))), max(1, b.bit_length())
    p, cost, _, _ = code(K, B)
    m = (b+p-1)//p
    h = max(0, (m-1).bit_length())
    rows = []
    for i in range(m):
        addr = tuple((int(bit), 0, LEFT) for bit in digits(i, h))
        block = data[i*p:(i+1)*p].ljust(p, "0")
        body = encode(int(block, 2), K, B)
        for ext in range(3):
            row = 1, 2, ((ext, ext, STAY),)+addr+body+((0, 0, STAY),)*fixed
            expected = 5+4+2*ext+3*h+i.bit_count()+cost+4*fixed
            assert len(literal(row)) == expected
            rows.append(row)
    # Data-row projection only, deliberately excluding the controller.
    d = 1+h+K+fixed
    bits = table(4, d, B+2, rows)
    assert len(bits) == 4+d+B+2+3*m+4+sum(len(literal(row)) for row in rows)
    return rows, h, K, B, p


def read_columns(rows, h, K, B, p, ext, b):
    by_address = {}
    for _, _, cells in rows:
        if cells[0][0] != ext:
            continue
        assert cells[0] == (ext, ext, STAY)
        addr = "".join(str(r) for r, _, _ in cells[1:1+h])
        assert addr not in by_address
        data = cells[1+h:1+h+K]
        by_address[addr] = digits(decode(tuple(probe(c, B) for c in data), B), p)
    return "".join(by_address[digits(i, h)] for i in range(len(by_address)))[:b]


def checks():
    count = 0
    for B in (1, 2, 4):
        for atom in atoms(B):
            assert probe(atom, B) == atom
        for K in (1, 2, 3):
            p, w, counts, A = code(K, B)
            brute = [s for s in product(A, repeat=K) if sum(map(atom_cost, s)) == w]
            assert len(brute) == counts[K][w]
            for i in range(1 << p):
                assert encode(i, K, B) == brute[i]
                assert decode(brute[i], B) == i
                count += 1
    print("equal-cost ranks checked", count)
    # A joint read guard has exactly one successful proposal per address.
    B, K = 3, 3
    for value in range(1 << code(K, B)[0]):
        word = encode(value, K, B)
        correct = tuple(r for r, _, _ in word)
        assert sum(guess == correct for guess in product(range(B+1), repeat=K)) == 1
    rng = Random(17)
    examples = ["", "0", "1", "01", "001", "0001"]
    examples.extend(digits(rng.getrandbits(b), b) for b in
                    (4, 7, 15, 16, 17, 80, 81, 82, 255, 256, 257, 1000, 4096))
    for data in examples:
        rows, h, K, B, p = listed(data)
        rng.shuffle(rows)
        for ext in range(3):
            assert read_columns(rows, h, K, B, p, ext, len(data)) == data
    print("reordered payloads and initial symbols", 3*len(examples))
    pair = next((i, v) for i in range(1 << code(2, 3)[0])
                if (v := encode(i, 2, 3)) != v[::-1] and
                v[::-1] in {encode(j, 2, 3) for j in range(1 << code(2, 3)[0])})
    print("data-column swap changes rank", pair[0], decode(pair[1][::-1], 3))
    assert 0+LEFT-1 < 0 < 2+LEFT-1
    for K in (4, 16, 64, 128):
        p, w, _, _ = code(K, 10)
        print("triple bank K, cap, bits, cost", K, 10, p, w)


if __name__ == "__main__":
    checks()
