"""Print, parse and exercise the two-input tables of cube.md on synthetic data."""
from itertools import product


def length(m):
    return 2*m*(2*(m-1).bit_length() + 4)


def sizes(m):
    assert m >= 64
    w = (m-1).bit_length()
    ell = (m//w).bit_length()-1
    n = 1 << ell
    count = (m-2*n-2*w-6)//2
    assert 3*n <= m and count >= 2
    return ell, count


def encode(m, ell, pairs, cut=True):
    # Little-endian fields. The index of a truth-table entry is 2*x+y.
    n = 1 << ell
    assert 3*n <= m and pairs
    w = (m-1).bit_length()
    banks = list(range(n, 3*n))
    free = iter(i for i in range(1, m) if i < n or i >= 3*n)
    h = (len(pairs)-1).bit_length()
    height = h+1
    time = [next(free) for _ in range(height+3)]
    flag, stop = next(free), next(free)
    # Zero is the stored root. An unused pin may be any different coordinate.
    def unary(i, table):
        return (i, 1 if i == 0 else 0, table)

    zero = (0, 1, 0)
    succ, pred = [zero]*m, [zero]*m
    def put(i, level, record):
        succ[i] = record
        pred[i] = (i, time[level+1], 8)

    for j, a in enumerate(banks):
        put(a, 0, (0, 1, 15*((j % n).bit_count() & 1)))
    taps = []
    for a, b in pairs:
        assert 0 <= a < n and 0 <= b < n
        i = next(free) if h else 0
        taps.append(i)
        put(i, 1, (n+a, 2*n+b, 6))
    layer = taps
    for j in range(1, h+1):
        above = []
        for r in range(0, len(layer), 2):
            i = next(free) if j < h else 0
            record = ((layer[r], layer[r+1], 6) if r+1 < len(layer)
                      else unary(layer[r], 12))
            put(i, j+1, record)
            above.append(i)
        layer = above
    assert layer == [0]

    for j, i in enumerate(time):
        succ[i] = ((0, 1, 15) if j == 0 else unary(time[0], 12) if j == 1
                   else (time[j-1], time[j-2], 8))
        pred[i] = unary(time[j+1], 12) if j+1 < len(time) else zero
    succ[flag] = (time[height], time[height+1], 4 if cut else 0)
    succ[stop] = (flag, stop, 4)
    pred[flag], pred[stop] = unary(flag, 12), unary(stop, 12)

    data = []
    for a, b, t in succ+pred:
        assert 0 <= a < m and 0 <= b < m and a != b
        for value, size in [(a, w), (b, w), (t, 4)]:
            data.extend((value >> j) & 1 for j in range(size))
    assert len(data) == length(m)
    varying = [i*(2*w+4)+off+j for i in taps for off in [0, w] for j in range(ell)]
    return data, varying, height


def decode(m, data):
    w = (m-1).bit_length()
    stride = 2*w+4

    def get(i, width):
        return sum(b << j for j, b in enumerate(data[i:i+width]))

    records = [(get(i, w), get(i+w, w), get(i+2*w, 4))
               for i in range(0, len(data), stride)]
    assert len(records) == 2*m
    return records[:m], records[m:]


def apply(records, word):
    return sum(((t >> (2*((word >> a) & 1) + ((word >> b) & 1))) & 1) << i
               for i, (a, b, t) in enumerate(records))


def all_tails(m, succ, pred):
    # Parallel test on all 2^m labels. A bit position stands for one vertex.
    mask = (1 << (1 << m))-1
    x = [mask // ((1 << (1 << j))+1) << (1 << j) for j in range(m)]

    def parallel(records, words):
        def select(a, b, table):
            val = 0
            for j in range(4):
                if table >> j & 1:
                    val |= (a if j & 2 else ~a) & (b if j & 1 else ~b)
            return val & mask
        return [select(words[a], words[b], table) for a, b, table in records]

    same = mask
    for first, last in zip(x, parallel(pred, parallel(succ, x)), strict=True):
        same &= ~(first ^ last)
    tails = set()
    while same:
        bit = same & -same
        tails.add(bit.bit_length()-1)
        same -= bit
    return tails


def audit(m, ell, pairs, exhaustive=False):
    data, pins, height = encode(m, ell, pairs)
    succ, pred = decode(m, data)
    # Obtain the reference path without the cut. Test actual raw tables with the cut.
    reference, _ = decode(m, encode(m, ell, pairs, False)[0])
    vertices = [0]
    for _ in range(height+3):
        vertices.append(apply(reference, vertices[-1]))
    assert len(set(vertices)) == len(vertices)
    assert apply(pred, 0) == 0 and apply(pred, apply(succ, 0)) == 0
    expected = set(zip(vertices, vertices[1:]))
    expected.remove((vertices[height+1], vertices[height+2]))
    if exhaustive:
        tails = all_tails(m, succ, pred)
    else:
        candidates = set(vertices) | {v ^ (1 << i) for v in vertices for i in range(m)}
        tails = {v for v in candidates if apply(pred, apply(succ, v)) == v}
    assert {(v, apply(succ, v)) for v in tails} == expected
    heads = {y for _, y in expected}
    answers = (tails ^ heads)-{0}
    assert answers == set(vertices[-3:])
    colour = sum((a ^ b).bit_count() for a, b in pairs) & 1
    assert {v & 1 for v in answers} == {colour}
    assert sum(data[i] for i in pins) % 2 == colour
    return data, pins


def checks():
    graphs = total = 0
    for count, m in [(1, 12), (2, 15), (3, 19)]:
        for addresses in product(range(2), repeat=2*count):
            pairs = list(zip(addresses[::2], addresses[1::2]))
            audit(m, 1, pairs, True)
            graphs += 1
            total += 1 << m
    print(f"exhaustive graphs={graphs} labels={total}")
    flips = 0
    for m in (64, 79, 128):
        ell, count = sizes(m)
        mask = (1 << ell)-1
        pairs = [(i*3 & mask, (i+1)*5 & mask) for i in range(count)]
        base, pins = audit(m, ell, pairs)
        assert len(pins) == len(set(pins)) == 2*count*ell
        for j, position in enumerate(pins):
            offset = j // (2*ell)
            p = list(pairs)
            q = list(p[offset])
            q[(j//ell) % 2] ^= 1 << (j % ell)
            p[offset] = tuple(q)
            # Reprint from the changed address without editing the old byte sequence.
            new, newpins, _ = encode(m, ell, p)
            assert pins == newpins
            assert [k for k in range(len(base)) if base[k] != new[k]] == [position]
            if j < 2*ell or j >= len(pins)-2*ell:
                audit(m, ell, p)
            flips += 1
    print(f"single-bit reprints={flips}")
    for m in range(64, 100001):
        ell, count = sizes(m)
        width = 2*(1 << ell) + 2 + (count-1).bit_length() + 4
        while count > 1:
            width += count
            count = (count+1)//2
        assert width + 1 <= m
    print("layout fits every m from 64 to 100000")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    checks()
