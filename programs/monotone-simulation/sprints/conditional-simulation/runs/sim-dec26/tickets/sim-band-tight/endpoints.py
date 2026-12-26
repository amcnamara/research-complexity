"""Check the endpoint construction on a signed source with missing keys."""
from itertools import product


def source(x, frozen=None):
    incoming = []
    terms = []

    def negate(bit):
        j = len(incoming)
        incoming.append(bit)
        z = 1-bit if frozen is None else frozen[j]
        terms.append(bit & z)
        return z

    first = negate(x[2])
    negate(x[2] | first)
    negate(x[3])
    y = (x[0] & x[1]) | (x[2] & x[3]) | max(terms)
    return (*incoming, y)


def complements(x, weight):
    values = list(x)
    log = []
    for j in range(1, len(x)):
        for i in reversed(range(j)):
            a, b = values[i:i+2]
            log.append((i, a, b))
            values[i:i+2] = [a | b, a & b]
    bits = [int(j >= weight) for j in range(len(x))]
    for i, a, b in reversed(log):
        c, d = bits[i:i+2]
        bits[i:i+2] = [c | (b & d), c | (a & d)]
    if sum(x) == weight:
        assert all(a+b == 1 for a, b in zip(bits, x))
    return bits


def data(x, low, high, m):
    left, right = complements(x, low), complements(x, high)
    # A parity bit is evaluated from both rails at the endpoint.
    def color(bar):
        bit = (x[4] & bar[5]) | (bar[4] & x[5])
        return min(m-1, 2*bit + x[5])
    return (x[0] & x[1], x[0] | x[2], int(sum(x) > low), int(sum(x) >= high),
            left[0] | left[1], right[0] & right[2], color(left), color(right))


def shared_query(x, requests, lookup, aux):
    if not requests:
        return 0
    A, B, above, top, inv_a, inv_b, lo_color, hi_color = aux
    real = [t for t in requests if t < len(lookup)]
    columns = [lookup[t] for t in real]
    enabled = any(row is not None for row in columns)
    z = [int(any(row and not row[j] for row in columns)) for j in range(4)]
    *ins, y = source(x, z)
    y |= z[-1]
    for u, c in zip(reversed(ins), reversed(z[:-1])):
        y = (u & c) | ((u | c) & y)
    old = enabled & y
    # Out-of-range queries are padded by zeros, with their type disabled.
    if not real:
        return 0
    return int((A and (above or any(2*lo_color+1 >= t for t in real))) or
               (B and old and (above or inv_a)) or
               (top and inv_b and any(2*hi_color >= t for t in real)))


def decode(x, m, lookup, aux, fault=None):
    p = (m-1).bit_length()
    flags = [0]
    word = 0
    for bit in reversed(range(p)):
        # Use actual binary prefixes as the active node numbers.
        thresholds = [2*((2*i+1) << bit) for i in flags]
        b = shared_query(x, thresholds, lookup, aux)
        word = 2*word+b
        inv = 1-b
        if fault and bit == fault[0]:
            inv = b if fault[1] == 'wire' else fault[1]
        flags = [2*i+j for i in flags for j, active in enumerate((inv, b)) if active]
    return word, shared_query(x, [2*i+1 for i in flags], lookup, aux)


def check(low, high):
    words = [x for x in product((0, 1), repeat=10) if low <= sum(x) <= high]
    ranks = {}
    prev = r = 0
    for key in sorted({source(x) for x in words}):
        r += prev > key[-1]
        ranks[key] = r
        prev = key[-1]
    m = r+1
    assert len(ranks) == 7 and m == 3
    lookup = [next((k for k, v in ranks.items() if 2*v+k[-1] >= t), None)
              for t in range(2*m)]
    aux = {x: data(x, low, high, m) for x in words}
    anchors = {}
    changed = asc = desc = 0
    for x in words:
        key = source(x)
        f = key[-1]
        A, B, above, top = aux[x][:4]
        c = min(m-1, 2*(x[4] ^ x[5]) + x[5])
        s = ranks[key]
        if A:
            s = m-1 if above else c
        if not B:
            s = c if top else 0
        if (A and not above) or (not B and top):
            anchors[s, f] = x
        asc += s > ranks[key]
        desc += s < ranks[key]
        changed += s != ranks[key]
        for t in range(1, 2*m):
            assert shared_query(x, [t], lookup, aux[x]) == (2*s+f >= t)
        assert decode(x, m, lookup, aux[x]) == (s, f)
    assert len(anchors) == 2*m and changed == asc+desc and min(asc, desc) > 0
    for j in range((m-1).bit_length()):
        for fault, row in [(0, (0, 1)), ('wire', (0, 1)), (1, (1 << j, 0))]:
            x = anchors[row]
            assert decode(x, m, lookup, aux[x], (j, fault))[1] != row[1]
    return len(words), len(words)*(2*m-1), asc, desc, len(anchors), 3*(m-1).bit_length()


if __name__ == '__main__':
    print('words, queries, raised, lowered, anchors, faults',
          *map(sum, zip(*(check(lo, hi) for lo in range(4, 7)
                          for hi in range(lo, 7)))))
