"""Finite replay on a fixed two-witness-bit template. No external inputs."""

from collections import Counter
from itertools import product

BIT = "01"
WORDS = ["".join(pair) for pair in product(BIT, repeat=2)]


def rows(x, table, colour, mixed):
    # Slots c,t,r,u,v,marker,x0,x1,eq,choice,accept,guard.
    # u,v are the witness, initial values of all other slots are unrestricted.
    succ = [
        ((1,), colour + str(int(colour) ^ mixed)), ((1,), BIT), ((), "1"),
        ((3,), BIT), ((4,), BIT), ((), "1"),
        ((5,), "0" + x[0]), ((5,), "0" + x[1]),
        ((3, 6), "1001"), ((4, 7), table), ((8, 9), "0001"),
        ((10, 11), "1000"),
    ]
    pred = [((1,), "0" + colour), ((1,), BIT), ((), "0")]
    pred.extend(((1, i), "0001") for i in range(3, len(succ)))
    return succ, pred


def cycles(base):
    # The last bit selects a full copy of the cube paired by colour flips.
    result = []
    for i, (before, table) in enumerate(base):
        names = tuple(sorted({len(base), i, *before}))
        entries = []
        for bits in product(BIT, repeat=len(names)):
            word = dict(zip(names, bits))
            if word[len(base)] == "1":
                entries.append(str(int(word[i]) ^ (i == 0)))
            else:
                entries.append(table[index(word, before)])
        result.append((names, "".join(entries)))
    return result + [((len(base),), BIT)]


def index(word, names):
    key = 0
    for name in names:
        key = 2 * key + int(word[name])
    return key


def serialize(maps, k):
    m = len(maps[0])
    fields = ["1" * m + "0"]
    for vector in maps:
        assert len(vector) == m
        for names, table in vector:
            assert len(set(names)) == len(names) <= k
            assert all(0 <= i < m for i in names)
            assert len(table) == 1 << len(names)
            fields.append(format(len(names), f"0{k.bit_length()}b"))
            for i in range(k):
                value = names[i] + 1 if i < len(names) else 0
                fields.append(format(value, f"0{m.bit_length()}b"))
            fields.append(table.ljust(1 << k, "0"))
    return "".join(fields)


def parse(bits, k):
    m = bits.index("0")
    pos = m + 1

    def take(size):
        nonlocal pos
        pos += size
        return bits[pos-size:pos]

    maps = []
    for _ in range(2):
        vector = []
        for _ in range(m):
            a = int(take(k.bit_length()), 2)
            names = tuple(int(take(m.bit_length()), 2) - 1 for _ in range(k))
            table = take(1 << k)
            assert names[a:] == (-1,) * (k-a)
            assert "1" not in table[1 << a:]
            vector.append((names[:a], table[:1 << a]))
        maps.append(vector)
    assert pos == len(bits) == m+1+2*m*(k.bit_length()+k*m.bit_length()+(1 << k))
    return tuple(maps)


def evaluate(vector, word):
    return "".join(table[index(word, names)] for names, table in vector)


def audit(table, colour, mixed, padded, counts):
    prints = []
    heads = set()
    for x in WORDS:
        k = 4 if padded else 2
        maps = rows(x, table, colour, mixed)
        if padded:
            maps = tuple(cycles(vector) for vector in maps)
        bits = serialize(maps, k)
        prints.append(bits)
        succ, pred = parse(bits, k)
        assert (succ, pred) == maps
        m = len(succ)
        z = "0" * m
        head = evaluate(succ, z)
        heads.add(head)
        assert evaluate(pred, z) == evaluate(pred, head) == z != head
        assert head.startswith(colour + "01")
        edges = set()
        for num in range(1 << m):
            a = format(num, f"0{m}b")
            b = evaluate(succ, a)
            if evaluate(pred, b) == a:
                edges.add((a, b))
        # Predict from the two free bits and the original witness relation.
        good = {u+v for u, v in WORDS
                if u == x[0] and table[int(v + x[1], 2)] == "1"}
        want = {(z, head)}
        for w in good:
            data = w + "1" + x + "1110" + ("0" if padded else "")
            want.add((colour + "10" + data, str(int(colour) ^ mixed) + "11" + data))
        if padded:
            for num in range(1 << (m-1)):
                v = format(num, f"0{m-1}b") + "1"
                want.add((v, str(1-int(v[0])) + v[1:]))
        assert edges == want
        ends = ({u for u, _ in edges} ^ {v for _, v in edges}) - {z}
        assert len(ends) == 1 + 2 * len(good)
        disagreement = len({v[0] for v in ends}) == 2
        assert disagreement == (mixed == 1 and bool(good))
        if not disagreement:
            assert {v[0] for v in ends} == {colour}
            for phase in BIT:
                for p in ["", *BIT, *WORDS]:
                    actual = any(v.startswith("11" + phase + p) for v in ends)
                    expected = colour == "1" and any(w.startswith(p) for w in good)
                    assert actual == expected
                    counts["phase_blocks"] += 1
        counts["mixed"] += disagreement
        counts["vertices"] += 1 << m
        counts["rows"] += 1
        counts[f"witnesses_{len(good)}"] += 1
    assert len(heads) == 1
    columns = Counter("".join(c) for c in zip(*prints))
    assert set(columns) <= {"0000", "1111", "0011", "0101"}
    assert columns["0011"] == columns["0101"] == (2 if padded else 1)


def main():
    assert __debug__
    totals = Counter()
    for table, colour, mixed in product(range(16), BIT, range(2)):
        audit(format(table, "04b"), colour, mixed, False, totals)
    for colour in BIT:
        audit("1001", colour, 0, True, totals)
    print(dict(sorted(totals.items())))


if __name__ == "__main__":
    main()
