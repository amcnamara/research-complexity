"""Structural controls. Exhaust a fixed two-vertex toy and the physical weight tree."""
from itertools import product


def selector(n, width):
    # Bit vectors over all n+1 possible weights after the prefix table.
    # Named leaves are ordered by the actual shared quotient.
    ones = (1 << (n+1))-1
    quotient_count = n//width + 1
    k = (quotient_count-1).bit_length()
    frontier = [(0, 1 << k, ones)]
    inverters = 0
    binary = 0
    while len(frontier) < (1 << k):
        compare = 0
        for lo, hi, flag in frontier:
            mid = (lo+hi)//2
            threshold = ones & (ones << (mid*width))
            compare |= threshold & flag
            binary += 2
        other = ones ^ compare
        inverters += 1
        nxt = []
        for lo, hi, flag in frontier:
            mid = (lo+hi)//2
            nxt += [(lo, mid, flag & other), (mid, hi, flag & compare)]
            binary += 2
        frontier = nxt
    assert inverters == k and binary < 8*quotient_count
    all_flags = 0
    for j, _, flag in frontier:
        assert all_flags & flag == 0
        all_flags |= flag
        assert flag == sum(1 << x for x in range(n+1) if x//width == j)
    assert all_flags == ones
    suffix = 0
    allow = [0]*n
    for j, _, flag in frontier[:quotient_count]:
        suffix |= flag
        for i in range(max(0, n-width*(j+1)), n-width*j):
            allow[i] = suffix
    for x in range(n+1):
        pad = [bit >> x & 1 for bit in allow]
        p = n-width*(x//width)
        assert pad == [1]*p+[0]*(n-p)
        assert n <= x+sum(pad) < n+width
        assert n-width < 2*n-x-p <= n
    return inverters


def duality():
    # Shape with repeated wires and both constants. Dualize the whole positive circuit.
    gates = [(0, 4, 2), (1, 5, 1), (1, 6, 7), (0, 8, 3), (1, 9, 0), (0, 10, 8)]

    def run(raw, inverse):
        a = list(raw) + [inverse, 1-inverse]
        for op, x, y in gates:
            a.append(a[x] | a[y] if op ^ inverse else a[x] & a[y])
        return a[-1]

    for bits in product(range(2), repeat=4):
        assert run(bits, 1) == 1-run([1-x for x in bits], 0)


def closures():
    # Two stars, each incident to the same two labelled edges.
    # Left has charge one. No claim that this is the large split graph.
    ports = list(product(range(2), repeat=3))
    columns = [int(i == 0) | 2 << a | 8 << b for i, a, b in ports]
    coherent = [(1 << j) | (1 << (j+4)) for j in range(4)]
    tables = []
    for values in range(16):
        functional = 1 | values << 1
        enabled = sum(1 << j for j, v in enumerate(columns)
                      if (functional & v).bit_count() % 2 == 0)
        tables.append(enabled)
    sums = []
    for subset in range(256):
        total = 0
        for j, col in enumerate(columns):
            if subset >> j & 1:
                total ^= col
        sums.append(total)
    assert all(sums[w] == 1 for w in coherent)
    u = v = gap = agreements = 0
    for mask in range(256):
        positive = any(row & mask == row for row in coherent)
        negative = any(mask & word == mask for word in tables)
        answer = any(sums[z] == 1 and z & mask == z for z in range(256))
        assert not (positive and negative)
        assert (not positive or answer) and (not negative or not answer)
        u += positive
        v += negative
        gap += not positive and not negative
        for minus, plus in product(range(2), repeat=2):
            if (negative and minus) or (positive and not plus):
                continue
            for guess in range(2):
                if (minus, plus) == (0, 1) and guess != answer:
                    continue
                out = minus or (plus and guess)
                assert (not positive or out) and (not negative or not out)
                agreements += 1
    print("two-star experiment", u, v, gap, agreements)


if __name__ == "__main__":
    gates = [selector(n, w) for n in range(1, 74) for w in range(1, n+2)]
    print("weight trees", len(gates), max(gates))
    duality()
    closures()
