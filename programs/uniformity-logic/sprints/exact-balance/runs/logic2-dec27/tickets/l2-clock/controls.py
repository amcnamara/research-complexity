"""Finite checks of the exact-balance clock proof. No graph search or simulation search."""

from itertools import product


def u(number):
    return "1" * number + "0"


def frame(word):
    return u(len(word)) + word


def pack(e, x, a):
    return frame(e) + frame(x) + "1" * a


def fields(*numbers):
    return "".join(map(u, numbers))


def parse(y):
    """Decode the two frames and the unary remainder, including the entire table."""
    def unary(bits):
        n = bits.index("0")
        return n, bits[n + 1:]

    def take(bits):
        n, tail = unary(bits)
        if n > len(tail):
            raise ValueError("short frame")
        return tail[:n], tail[n:]

    if set(y) - {"0", "1"}:
        raise ValueError("alphabet")
    e, rest = take(y)
    x, suffix = take(rest)
    if "0" in suffix:
        raise ValueError("suffix")

    def number(bound=None):
        nonlocal e
        num, e = unary(e)
        if bound is not None and num >= bound:
            raise ValueError("out of range")
        return num

    q, k, r, s = (number() for _ in range(4))
    if not q or not k or r < 3:
        raise ValueError("header")
    rows = []
    for _ in range(s):
        source, dest = number(q - 1), number(q)
        ops = [(number(r), number(r), number(3)) for _ in range(k)]
        rows.append((source, dest, ops))
    if e:
        raise ValueError("trailing field")
    return (q, k, rows), x, len(suffix)


def rejects_parse(y):
    try:
        parse(y)
    except ValueError:
        return True
    return False


def check_trace(y, selected):
    """Check just the supplied list of row indices as a complete accepting path."""
    (q, k, rows), x, a = parse(y)
    if len(selected) > 2**a:
        return False
    tapes = [{} for _ in range(k)]
    tapes[0] = {i: 1 + int(bit) for i, bit in enumerate(x)}
    heads, state = [0] * k, 0
    for row in selected:
        src, dest, ops = rows[row]
        if src != state:
            return False
        for tape, h, (read, _, move) in zip(tapes, heads, ops):
            if tape.get(h, 0) != read or h + move - 1 < 0:
                return False
        for i, (_, write, move) in enumerate(ops):
            tapes[i][heads[i]] = write
            heads[i] += move - 1
        state = dest
    return state == q - 1


def examples():
    initial = fields(1, 1, 3, 0)
    dead = fields(2, 1, 3, 0)
    table = (fields(3, 2, 3, 4)
             + fields(0, 1, 1, 2, 2, 0, 2, 1)   # write both, advance first
             + fields(1, 2, 0, 0, 0, 2, 2, 1)   # see blank and 2, return
             + fields(0, 2, 1, 1, 1, 0, 0, 0)   # second head exits left
             + fields(0, 2, 1, 1, 1, 0, 0, 1))  # direct success
    assert check_trace(pack(initial, "", 0), [])
    assert not check_trace(pack(dead, "", 0), [])
    assert check_trace(pack(table, "0", 0), [3])
    assert not check_trace(pack(table, "0", 0), [0, 1])
    same = pack(table, "0", 1)
    assert check_trace(same, [3]) and check_trace(same, [0, 1])
    assert not check_trace(same, [2])
    assert not check_trace(pack(table, "00", 1), [0, 1])
    assert not check_trace(pack(table, "", 1), [3])
    bad = ["", "1", "00", frame(initial), frame(initial) + "1010",
           pack(initial, "", 1) + "0", pack(initial, "", 0) + "x"]
    for e in (fields(0, 1, 3, 0), fields(1, 0, 3, 0), fields(1, 1, 2, 0),
              initial + u(0), table[:-1], fields(1, 1, 3, 1, 0, 0, 0, 0, 1),
              fields(2, 1, 3, 1, 0, 2, 0, 0, 1), fields(2, 1, 3, 1, 0, 1, 3, 0, 1),
              fields(2, 1, 3, 1, 0, 1, 0, 0, 3)):
        bad.append(pack(e, "0", 1))
    assert all(rejects_parse(y) for y in bad)
    return [initial, dead, table], len(bad)


def ticks(j, d):
    return 2*j + 3 + (j + 2)**d


def size(y, d, c):
    j = int("1" + y, 2)
    n = 2*c*(ticks(j, d) + 1)**2
    assert n.bit_length() <= (2*c).bit_length() + 2*((len(y) + 2)*d + 2)
    return n


def main():
    tables, bad = examples()
    # A unary test sees the right delimiter on test tick j+2.
    # If j=1 it waits another three ticks. Both branches can finish at tick 11.
    assert 2*1 + 3 + 3 + 3 == 2*2 + 3 + 4 == 11
    assert (ticks(1, 2), ticks(2, 2)) == (14, 23)
    # A second test accepts only j=2 three ticks after its delimiter.
    # Ungated, this gives the intended target for the rejected j=1.
    assert 2*2 + 3 + 4 + 3 == ticks(1, 2)
    assert int("1", 2) == 1 and int("01", 2) == int("1", 2)
    assert size("1", 2, 1) != size("01", 2, 1)

    previous = {}
    count = 0
    for b in range(11):
        for bits in product("01", repeat=b):
            x = "".join(bits)
            assert rejects_parse(x)  # even the shortest valid header needs more room
            for d, c in product((1, 2, 5, 17), (1, 99)):
                n = size(x, d, c)
                assert n > previous.get((d, c), 0)
                previous[d, c] = n
            for e, K in product(tables, (1, 3)):
                a = K*(b+1)
                y = pack(e, x, a)
                assert len(y) == 2*len(e) + 2*b + a + 2
                assert parse(y)[1:] == (x, a)
                size(y, 17, 99)
                count += 1
    print(f"{bad} malformed fixtures, {2**11-1} short words, {count} framed round trips")
    print("Early collision at 11, gated times 14 and 23, false positive at 14 if ungated.")


if __name__ == "__main__":
    main()
