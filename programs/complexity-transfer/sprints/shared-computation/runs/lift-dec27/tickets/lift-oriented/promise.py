"""Global replay for every mixture of two-letter promises at side two."""
from itertools import product


def replay(mask):
    # A full input has sites 0 (apex), 1, 2, then the exit bits.
    # An entry of an available or a rule word is indexed by its letter(s).
    def two(i):
        return (mask >> i) & 1

    def up(i, a):
        return 1 << a if two(i) else (3 if not a else 2)

    def available(i, b):
        return 1 << b if two(i) else (1 if b else 3)

    def tensor(x, y):
        return sum(((x >> i) & (y >> j) & 1) << (2*i+j)
                   for i, j in product(range(2), repeat=2))

    def evaluate(inp):
        c0, c1, a, b, ex = inp
        t = tensor(a, b)
        root = int(bool(c0 & t)) + 2*int(bool(c1 & t))
        return root, bool(root & ex)

    def row(a):
        apex, i, j = a
        t = tensor(up(1, i), up(2, j))
        return (15 if not two(0) else 0 if apex else t, t if apex else 0,
                1 << i if two(1) else 1+i*2, 1 << j if two(2) else 1+j*2,
                up(0, apex))

    def col(b):
        u, a, c = [available(i, bit) for i, bit in enumerate(b)]
        t = tensor(a, c)
        return (15 if u & 1 else 15 ^ t, 15 if u & 2 else 15 ^ t, a, c, 3 ^ u)

    # Exhaust promised input tables. Check upward closure by single-bit raises.
    tables = [v for v in range(16)
              if (two(1) or not ((v & 3) & ~(v >> 2)))
              and (two(2) or not ((v & 5) & ~(v >> 1)))]
    options = [(1, 2) if two(i) else (1, 3) for i in (1, 2)]
    count = 0
    for z in product(tables if two(0) else (15,), tables, *options,
                     range(4) if two(0) else (0, 2, 3)):
        root, accept = evaluate(z)
        if root not in ((1, 2) if two(0) else (1, 3)):
            continue
        values = (root, z[2], z[3])
        if accept:
            a = [int(bool(g & 2)) for g in values]
            assert all(not (x & ~y) for x, y in zip(row(a), z))
        else:
            b = [int(g == 2 if two(i) else g == 1) for i, g in enumerate(values)]
            assert all(not (x & ~y) for x, y in zip(z, col(b)))
        count += 1

    # Every nonempty row set and its largest legal column set suffice.
    pairs = {}
    words = list(product(range(2), repeat=3))
    for i, a in enumerate(words):
        for j, b in enumerate(words):
            x, y = row(a), col(b)
            assert evaluate(x)[1] and not evaluate(y)[1]
            diff = [u & ~v for u, v in zip(x, y)]
            sep = (diff[0] | diff[1] << 4, diff[2], diff[3], diff[4])
            w, u, v = [aa ^ bb if two(k) else aa & bb
                       for k, (aa, bb) in enumerate(zip(a, b))]
            assert tuple(map(bool, sep)) == (w and not (u or v), u, v, not w)
            pairs[i, j] = sep
    rects = 0
    for label, bits in enumerate((8, 2, 2, 2)):
        for rows in range(1, 256):
            common = (1 << bits)-1
            nonempty = False
            for j in range(8):
                xs = [pairs[i, j][label] for i in range(8) if rows >> i & 1]
                if all(xs):
                    nonempty = True
                    for k in xs:
                        common &= k
            if nonempty:
                assert common
                rects += 1
    return count, rects


if __name__ == "__main__":
    results = [replay(m) for m in range(8)]
    print("promised inputs, nonempty row-set tests", tuple(map(sum, zip(*results))))
