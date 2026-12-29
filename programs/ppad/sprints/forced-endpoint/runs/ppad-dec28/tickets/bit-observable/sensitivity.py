"""Check the printed examples and their entire mutual graphs in stronger.md."""
from functools import cache
from itertools import product


W = 3
M = 1 << W
HEADER = "1" * W + "0" + "1" * W
VERTICES = range(1 << M)


def unit(i):
    return 1 << (M - i - 1)


def bits(value, width):
    return format(value, f"0{width}b")


def width(k):
    return k.bit_length() + k * W + (1 << k)


def pack(k, s, p):
    def record(args, table):
        assert len(set(args)) == len(args) <= k and len(table) == 1 << len(args)
        assert all(0 <= j < M for j in args)
        return (bits(len(args), k.bit_length()) +
                "".join(bits(i, W) for i in args).ljust(k*W, "0") +
                table.ljust(1 << k, "0"))
    word = HEADER + "".join(record(*side.get(i, ([], "0")))
                            for side in (s, p) for i in range(M))
    assert len(word) == len(HEADER) + 2*M*width(k)
    return word


@cache
def decode(k, rec):
    start = k.bit_length()
    arity = int(rec[:start], 2)
    assert arity <= k
    places = [start + j*W for j in range(arity)]
    names = [int(rec[j:j+W], 2) for j in places]
    table = rec[-(1 << k):]
    support = 0
    for v in VERTICES:
        index = 0
        for i in names:
            index = 2*index + bool(v & unit(i))
        if table[index] == "1":
            support |= 1 << v
    return support


def check_graph(k, word, tails, colour):
    columns = [decode(k, word[i:i+width(k)])
               for i in range(len(HEADER), len(word), width(k))]

    def evaluate(side):
        return [sum(unit(i) for i, mask in enumerate(side) if mask >> v & 1)
                for v in VERTICES]

    s, p = evaluate(columns[:M]), evaluate(columns[M:])
    assert p[0] == p[s[0]] == 0 and s[0] != 0
    present = {v for v in VERTICES if p[s[v]] == v}
    assert present == tails
    ends = (present ^ {v for v in VERTICES if s[p[v]] == v}) - {0}
    assert len(ends) == 1 and bool(ends.pop() & unit(0)) == colour


def position(k, side, row, slot, bit):
    return len(HEADER) + (side*M+row)*width(k) + k.bit_length() + slot*W + bit


def sensitivity(k):
    count = 0
    for side, row, slot, bit in product(range(2), range(M), range(k), range(W)):
        def flip(j):
            return j ^ (1 << (W-1-bit))
        first = next(j for j in range(M)
                     if {j, flip(j)}.isdisjoint({0, row}))
        dummy = [j for j in range(M) if j not in (0, row, first, flip(first))][:k-1]
        assert len(dummy) == k-1
        table = ["0"] * (1 << k)
        table[1 << (k-1-slot)] = "1"
        words = []
        for name in (first, flip(first)):
            args = dummy.copy()
            args.insert(slot, name)
            test = args, "".join(table)
            if side:  # change P_row
                i = row
                s = {first: ([i], "01")}
                if i:
                    s.update({0: ([i], "01"), i: ([], "1")})
                else:
                    s[0] = ([0], "10")
                p = {i: test}
            else:  # change S_row
                i = first
                s = {0: ([i], "01"), i: ([], "1"), row: test}
                p = {i: ([row], "01")}
            word = pack(k, s, p)
            on = name == first
            check_graph(k, word, {0, unit(i)} if on else {0}, on ^ (i == 0))
            words.append(word)
        diff = [i for i, (a, b) in enumerate(zip(*words)) if a != b]
        assert diff == [position(k, side, row, slot, bit)]
        count += 1
    print(f"K={k} single-name-bit pairs {count}")


def wider():
    k, q, h = 3, 2, 2
    flags = (6, 7)
    count = [0, 0]
    for d in product("01", repeat=q):
        invariant = None
        a = unit(1) + sum(unit(b*q+i) for b in (1, 2) for i in range(q) if d[i] == "1")
        for names in product(range(q), repeat=2*h*len(flags)):
            s, p = {0: ([1], "01"), 1: ([1], "10")}, {1: ([0], "01")}
            for b, i in product((1, 2), range(q)):
                s[b*q+i], p[b*q+i] = ([], d[i]), ([0], "0"+d[i])
            varying = []
            for off, row in enumerate(flags):
                for side, records in enumerate((s, p)):
                    start = (2*off+side)*h
                    args = [(b+1)*q + names[start+b] for b in range(h)]
                    records[row] = (args+[row], "00000001" if side else "00000010")
                    varying.extend(position(k, side, row, b, W-1) for b in range(h))
            word = pack(k, s, p)
            assert [int(word[i]) for i in varying] == list(names)
            fixed = "".join(c for i, c in enumerate(word) if i not in varying)
            if invariant is None:
                invariant = fixed
            assert invariant == fixed
            good = all("0" in [d[i] for i in names[j:j+2*h]]
                       for j in range(0, len(names), 2*h))
            check_graph(k, word, {0, a} if good else {0}, good)
            count[good] += 1
    print("K=3 two data blocks, blue and red counts", count)


def xor():
    words = {}
    for x, y in product("01", repeat=2):
        s = {0: ([1], "01"), 1: ([1], "10"), 2: ([1], "0"+x),
             3: ([1], "0"+y), 4: ([1, 4], "0010")}
        p = {1: ([0], "01"), 4: ([2, 3, 4], "01000001")}
        word = pack(3, s, p)
        check_graph(3, word, {0, unit(1)} if x != y else {0}, x != y)
        words[x, y] = word
    assert len([col for col in zip(*words.values()) if len(set(col)) > 1]) == 2
    print("K=3 fixed P and two printed S bits, XOR verified")


if __name__ == "__main__":
    for locality in range(1, 5):
        sensitivity(locality)
    wider()
    xor()
