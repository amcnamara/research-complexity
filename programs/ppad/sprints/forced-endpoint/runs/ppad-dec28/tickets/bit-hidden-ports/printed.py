"""Individual-bit replay for the explicit circuit family in minority.md.
All switches address earlier wires. No mutable lookup table is an input.
"""


def build(k):
    m, s = 1 << k, 36 << k
    w = 2*s
    p, q = (2*w).bit_length(), w.bit_length()
    gates, taps = [], []
    x = list(range(2, p+2))
    y = list(range(p+2, p+q+2))

    def size():
        return p+q+2+len(gates)

    def gate(op, a, b=0):
        assert 0 <= a < size() and 0 <= b < size()
        gates.append((op, a, b))
        return size()-1

    def eq(bits, word):
        assert 0 <= word < 1 << len(bits)
        acc = 1
        for j, a in enumerate(bits):
            acc = gate(8 if (word >> j) & 1 else 4, acc, a)
        return acc

    def both(*bits):
        z = bits[0]
        for b in bits[1:]:
            z = gate(8, z, b)
        return z

    def either(*bits):
        z = bits[0]
        for b in bits[1:]:
            z = gate(14, z, b)
        return z

    def point(i, j):
        return both(eq(x, i), eq(y, j))

    # Exactly one of the prefix indicators holds at the query position.
    row = [1]
    for bit in reversed(y[3:k+3]):
        row = [gate(op, a, bit) for a in row for op in (4, 8)]
    while size() % m:
        gate(0, 0)
    base = size()
    for j in range(m):
        gate(12, int(j != 0))
    active = 0
    for a in row:
        taps.append(len(gates))
        active = either(active, gate(8, base, a))
    used = both(eq(x, w), eq(y[k+3:], 0), y[1], active)
    origin_x, origin_y = w-s//2, s//2
    zero = point(origin_x, origin_y)
    one = point(origin_x+1, origin_y+1)
    high = gate(3, either(used, zero, one))
    low = either(one, gate(4, used, y[0]))
    return p, q, gates, taps, (high, low)


def evaluate(gates, out, p, q, i, j):
    data = [0, 1]+[i >> l & 1 for l in range(p)]+[j >> l & 1 for l in range(q)]
    for op, a, b in gates:
        data.append(op >> (2*data[a]+data[b]) & 1)
    return 2 if data[out[0]] else data[out[1]]


def audit(k):
    p, q, gates, taps, out = build(k)
    m, s, w = 1 << k, 36 << k, 72 << k
    width = (p+q+1+len(gates)).bit_length()
    n = (2*(s.bit_length()+2+1)+3 + p+q+2 + len(gates)*(4+2*width)+2*width
         + p+q+1+1)
    locations = set()
    for row, tap in enumerate(taps):
        op, base, b = gates[tap]
        assert op == 8 and base % m == 0
        for j in range(k+1):
            mask = 0 if j == k else 1 << j
            assert (base ^ mask) < tap+p+q+2
            gates[tap] = (op, base ^ mask, b)
            if mask:
                locations.add(tap*(4+2*width)+4+j)
            change = {8*row+u: 1-u % 2 for u in (2, 3, 6, 7)} if mask else {}
            for y in range(1, 8*m+5):
                assert evaluate(gates, out, p, q, w, y) == change.get(y, 2)
            for i in (0, 1):
                x, y = w-s//2+i, s//2+i
                assert evaluate(gates, out, p, q, x, y) == i
                assert evaluate(gates, out, p, q, w-1, 8*row+2+i) == 2
        assert gates[tap] == (op, base, b)
    assert len(locations) == m*k
    print("width, gates, printed length and sensitive bits", k, len(gates), n, len(locations))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    for width in range(1, 6):
        audit(width)
