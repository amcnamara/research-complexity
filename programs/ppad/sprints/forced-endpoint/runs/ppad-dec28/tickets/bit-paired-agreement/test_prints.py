"""Serialize the array controls, read them back, and check their edges."""
from itertools import product


def serialize(d, mode, payload):
    m = 3 + d + len(payload)
    w = m.bit_length()

    def row(values, *args):
        assert len(values) == 1 << len(args)
        assert len(args) <= 2 and all(1 <= x <= m for x in args)
        names = args + (0,) * (2 - len(args))
        return (f"{len(args):02b}" + "".join(f"{x:0{w}b}" for x in names)
                + values.ljust(4, "0"))

    tag = row("01", 2)
    s = [row("0" if mode == "blue" else "1"), tag, row("1")]
    p = [tag if mode == "red" else row("0"), tag, row("0")]
    for i in range(4, 4 + d):
        s.append(row("01", i))
        p.append(row("0001", 2, i))
    for i, bit in enumerate(payload, start=d + 4):
        s.append(row("0" + bit, i))
        p.append(row("0"))
    return "1" * m + "0" + "".join(s + p)


def read(bits):
    m = bits.index("0")
    w = m.bit_length()
    stride = 2 + 2 * w + 4
    assert len(bits) == m + 1 + 2 * m * stride
    tables = []
    for j in range(m + 1, len(bits), stride):
        k = int(bits[j:j + 2], 2)
        names = [int(bits[j + 2 + i*w:j + 2 + (i+1)*w], 2) for i in range(2)]
        raw = bits[j + stride - 4:j + stride]
        assert 0 <= k <= 2 and all(1 <= x <= m for x in names[:k])
        assert not any(names[k:]) and "1" not in raw[1 << k:]
        tables.append((names[:k], raw))

    def evaluate(x, rows):
        def value(args, data):
            index = 0
            for name in args:
                index = index * 2 + int(x[name - 1])
            return data[index]
        return "".join(value(*r) for r in rows)

    return m, tables[:m], tables[m:], evaluate


def check():
    count = vertices = 0
    for d, mode, payload in product(range(1, 6), ("red", "mixed", "blue"),
                                    map("".join, product("01", repeat=3))):
        bits = serialize(d, mode, payload)
        m, s, p, evaluate = read(bits)
        assert "".join(raw[1] for _, raw in s[-len(payload):]) == payload
        root = "0" * m
        assert evaluate(root, p) == root
        actual = set()
        for x in map("".join, product("01", repeat=m)):
            y = evaluate(x, s)
            if evaluate(y, p) == x:
                actual.add((x, y))
        head = "0" if mode == "blue" else "1"
        tail = "1" if mode == "red" else "0"
        base = head + "01" + "0" * (m - 3)
        wanted = {(root, base)}
        for i in range(1 << d):
            suffix = f"{i:0{d}b}" + "0" * len(payload)
            wanted.add((tail + "10" + suffix, head + "11" + suffix))
        assert actual == wanted
        assert len({word for pair in actual for word in pair}) == 2 * len(wanted)
        assert {x[0] for pair in actual for x in pair if x != root} == {head, tail}
        count += 1
        vertices += 1 << m
    print("serialized prints, vertices", count, vertices)


if __name__ == "__main__":
    check()
