"""Finite checks for the printed K=2 subcubes in wiring.md. Standard library."""
from itertools import product


def bits(x, width):
    return format(x, f"0{width}b")


def example(w, r, d, names):
    m, q = 2**w, 2**r
    assert len(d) == q
    flags = [i for i in range(2, m) if i not in range(q, 2 * q)]
    assert len(names) == 2 * len(flags)
    header = "1" * w + "0" + bits(m - 1, w)
    # Each record has two slots. Tables are indexed by the active slots
    # in order. Unused slots and trailing table entries are zero.
    def record(indices, table):
        assert len(table) == 2 ** len(indices)
        return (bits(len(indices), 2) +
                "".join(bits(i, w) for i in indices).ljust(2*w, "0") +
                table.ljust(4, "0"))

    s = {0: record([1], "01"), 1: record([1], "10")}
    p = {0: record([], "0"), 1: record([0], "01")}
    for k, bit in enumerate(d):
        s[q+k] = record([], bit)
        p[q+k] = record([0], "0"+bit)
    positions = []
    for j, i in enumerate(flags):
        s[i] = record([q+names[2*j], i], "0010")
        p[i] = record([q+names[2*j+1], i], "0001")
        for offset in (0, m):
            start = len(header) + (i + offset) * (2*w+6) + 2 + w - r
            positions.extend(range(start, start+r))
    word = header + "".join(f[i] for f in (s, p) for i in range(m))
    assert len(word) == 2*w + 1 + 2*m*(2*w + 6)
    assert "".join(word[k] for k in positions) == "".join(bits(i, r) for i in names)
    return word, frozenset(positions)


def check_eight(r):
    w, m, q = 3, 8, 2**r
    rows = [bits(i, m) for i in range(2**m)]
    vectors = ["".join(x[i] for x in rows) for i in range(m)]
    cached = {}

    def column(record):
        if record not in cached:
            arity = int(record[:2], 2)
            assert arity <= 2
            indices = [int(record[2+w*k:2+w*(k+1)], 2) for k in range(arity)]
            table = record[-4:]
            cached[record] = [
                int(table[int("0" + "".join(vectors[k][i] for k in indices), 2)])
                for i in range(2**m)]
        return cached[record]

    def printed_map(records):
        return [sum(b << (m-1-k) for k, b in enumerate(row))
                for row in zip(*(column(rec) for rec in records))]

    totals = [0, 0]
    for d in map("".join, product("01", repeat=q)):
        fixed = None
        for names in product(range(q), repeat=2*(m-2-q)):
            word, positions = example(w, r, d, names)
            complement = "".join(c for i, c in enumerate(word) if i not in positions)
            if fixed is None:
                fixed = (complement, positions)
            assert fixed == (complement, positions)
            records = [word[i:i+2*w+6] for i in range(2*w+1, len(word), 2*w+6)]
            s, p = printed_map(records[:m]), printed_map(records[m:])
            a = s[0]
            assert p[0] == p[a] == 0 and a != 0
            good = all(d[i]+d[j] != "11" for i, j in zip(names[::2], names[1::2]))
            edges = {(u, s[u]) for u in range(2**m) if p[s[u]] == u}
            assert edges == ({(0, a), (a, s[a])} if good else {(0, a)})
            ends = [u for u in range(1, 2**m) if (p[s[u]] == u) != (s[p[u]] == u)]
            assert ends == [s[a] if good else a] and (ends[0] >= 128) == good
            totals[good] += 1
    print(f"r={r} all eight-bit graphs, blue and red counts {totals}")


def check_pair_restrictions():
    # Every residue on the remaining bits is attainable. Vary the target
    # separately in each block and allow either literal polarity.
    def pred(t, sign, length):
        return ((length % 3) == t) ^ sign

    for t, sign in product(range(3), (0, 1)):
        assert len({tuple(pred(t, sign, i+a+b) for i in range(3))
                    for a, b in product((0, 1), repeat=2)}) == 3
        for u, other, neutral in product(range(3), (0, 1), (0, 1)):
            op = min if neutral else max
            assert len({tuple(op(pred(t, sign, i+a), pred(u, other, j+b))
                              for i, j in product(range(3), repeat=2))
                        for a, b in product((0, 1), repeat=2)}) == 4
    print("modulo-three residuals have 3 or 4 distinct restrictions")


if __name__ == "__main__":
    check_eight(1)
    check_eight(2)
    check_pair_restrictions()
