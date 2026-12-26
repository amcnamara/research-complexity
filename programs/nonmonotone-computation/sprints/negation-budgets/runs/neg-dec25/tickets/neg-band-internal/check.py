"""Direct finite checks of (5), (8), (13), (18), (19) and (20).
Run python3 -B check.py. No optimization, circuit discovery or large instances.
"""
from collections import Counter
from functools import reduce
from itertools import combinations, product
from operator import xor


def words(n):
    return product((0, 1), repeat=n)


# Encode a subset of the two orientations by a mask in {0,1,2,3}.
def star(u, v):
    lo = ((u & v) != 0)
    hi = ((u & 1 and v & 2) or (u & 2 and v & 1))
    return int(lo) + 2 * bool(hi)


def possible(seq):
    return reduce(star, seq, 1)


def explicit(seq, coefficients):
    return {reduce(xor, (c for c, a in zip(coefficients, z) if a), 0)
            for z in words(len(seq)) if all(u & (1 << a) for u, a in zip(seq, z))}


def blocks(seq, width):
    flags = [possible(seq[j:j+width]) for j in range(0, len(seq), width)]
    present = all(flags)
    good = all(any(u & (1 << (1-a)) for u, a in zip(flags, z))
               for z in words(len(flags)) if sum(z) % 2)
    return present and good


def check_parities():
    n = 0
    for seq in product(range(4), repeat=4):
        ans = possible(seq)
        for width in range(1, 5):
            assert blocks(seq, width) == bool(ans & 1)
        for coeff in product(range(4), repeat=4):
            seen = {0}
            for u, c in zip(seq, coeff):
                seen = ({s for s in seen if u & 1} | {s ^ c for s in seen if u & 2})
            assert seen == explicit(seq, coeff)
            n += 1
        for high in (False, True):
            rows = [possible(tuple(3 if high else u for u in seq[i:i+2])) for i in (0, 2)]
            cols = [possible(tuple(u if high else 0 for u in seq[j::2])) for j in (0, 1)]
            a = bool((cols[0] & 1) | (cols[1] & 2))
            b = all(t & 1 for t in rows)
            assert a <= b
            assert (a or (b and not high)) == (a or (b and bool(ans & 1)))
    print("parity selector 512 words, block tests 1024, two-equation systems", n)


def line_gates(line):
    if len(line) == 1:
        return (1-line[0], line[0])
    mid = len(line) // 2
    a, b = line_gates(line[:mid]), line_gates(line[mid:])
    u, v = a[-2:], b[-2:]
    parts = (u[0]*v[0], u[1]*v[1], u[0]*v[1], u[1]*v[0])
    return a + b + parts + (max(parts[:2]), max(parts[2:]))


def check_taps():
    for k in (2, 4, 8):
        for parity in (0, 1):
            traces = [line_gates(z) for z in words(k) if sum(z) % 2 == parity]
            for tap in zip(*traces):
                if min(tap) != max(tap):
                    assert len(tap) <= 4 * sum(tap) <= 3 * len(tap)
    print("proper sums and products checked on both parities for 2, 4, 8 cells")


def line_samples(edges, k, axis):
    # Each output is a uniform completion in one law, limited to E.
    groups = []
    for j in range(k):
        indices = [i for i, e in enumerate(edges) if e[axis] == j]
        target = int(axis == 1 and j == 0)
        groups.append([sum(bit << i for bit, i in zip(z, indices))
                       for z in words(len(indices)) if sum(z) % 2 == target])
    return [sum(x) for x in product(*groups)]


def transcripts(edges, k, axis):
    groups = [sum(1 << i for i, e in enumerate(edges) if e[axis] == j) for j in range(k)]
    traces = Counter()
    for sample in line_samples(edges, k, axis):
        # Adaptive stopping and choice of line. Full answers are recorded.
        first = sample & groups[0]
        chosen = groups[0]
        if first:
            next_line = 1 + (first >> ((groups[0] & -groups[0]).bit_length()-1)) % (k-1)
            chosen |= groups[next_line]
        traces[chosen, sample & chosen] += 1
    return traces


def check_coupling(complete):
    k = 4
    edges = [(i, j) for i in range(k) for j in range(k) if complete or i != j or i == k-1]
    left, right = (transcripts(edges, k, side) for side in (0, 1))
    rows, cols = Counter(), Counter()
    for a, p in left.items():
        for b, q in right.items():
            common = a[0] & b[0]
            if common & (a[1] ^ b[1]):
                continue
            amount = (p * q) << common.bit_count()
            rows[a] += amount
            cols[b] += amount
    assert all(rows[a] == p * right.total() for a, p in left.items())
    assert all(cols[b] == q * left.total() for b, q in right.items())
    assert rows.total() == cols.total() == left.total() * right.total()
    assert len({m for m, _ in left}) > 1 and len({m for m, _ in right}) > 1
    print("coupling on", len(edges), "cells, transcript counts", len(left), len(right),
          "integer mass", rows.total())


def upper(bits):
    a, b, c, d = bits
    return (a or b) and (c or d)


def dual(bits):
    a, b, c, d = bits
    return (a and b) or (c and d)


def check_grids():
    single = Counter()
    for z in words(6):
        for g in (0, 1):
            rows = all(any(z[i:i+2]) for i in (0, 2, 4))
            collision = any(sum(z[j::2]) > 1 for j in range(2))
            single[g, g or rows, g and collision, rows, sum(z) >= 3] += 1
    count = 0
    for parts in product(single, repeat=4):
        guards, demands, fails, rows, big = zip(*parts)
        g = upper(guards)
        a, b = g and any(fails), g or all(demands)
        for j in (dual(rows), dual(big)):
            assert (a or (b and not g)) == (a or (b and j))
        mult = 1
        for t in parts:
            mult *= single[t]
        count += mult
    assert count == 128**4
    print("four grids of shape 3 by 2, summary classes", len(single), "words", count)


def trade_trace(delta):
    # The actual t=2, j=6 guard. Every individual port and binary gate
    # is included, including the frozen outputs for both cofactor copies.
    k, n = 4, 4**6
    wires = bytearray()
    positions = [*range(k), *range(k*k, k*k+k), *range(2*k*k, 2*k*k+3*k)]
    for g in delta:
        base = len(wires)
        wires.extend([g] * (n//2) + [1] * (n//2))
        for i, pos in enumerate(positions):
            at = base + 3*n//4 + 16*pos
            wires[at:at+4] = bytes([(1-g) * int(i % k == 0)] * 4)
    layer = wires[:]
    for level in range(16):
        layer = bytearray((x & y) if level % 2 else (x | y)
                          for x, y in zip(layer[::2], layer[1::2]))
        wires.extend(layer)
        if level == 1:
            data = layer
        if level == 11:
            assert layer == bytearray(delta)
    assert len(layer) == 1
    guard = layer[0]
    def fold(bits, and_gate):
        out = bits[0]
        for b in bits[1:]:
            out = out & b if and_gate else out | b
            wires.append(out)
        return out
    row_tests, grid_fails = [], []
    for i, g in enumerate(delta):
        raw = [data[(i*n + 3*n//4 + 16*pos)//4] for pos in positions]
        lo, hi = [g | d for d in raw], [g & d for d in raw]
        wires.extend(lo + hi)
        row_tests.extend(fold(lo[u:u+k], False) for u in range(0, len(lo), k))
        columns = []
        for c in range(k):
            pre, flags = hi[c], []
            for b in hi[c+k::k]:
                flags.append(pre & b)
                pre |= b
                wires.extend((flags[-1], pre))
            columns.append(fold(flags, False))
        grid_fails.append(fold(columns, False))
    r, s = fold(row_tests, True), fold(grid_fails, False)
    assert (r, s) == (1, 0)
    a, b = guard & s, guard | r
    wires.extend((a, b, b & 0, a | (b & 0), b & 1, a | (b & 1)))
    return guard, wires


def check_trades():
    patterns = ((0,0,1,1), (1,1,0,0), (0,1,0,1), (1,0,1,0))
    for high in (False, True):
        def trace(ids):
            bits = [b for j in ids for b in patterns[j]]
            delta = [v for b in bits for v in (b, b)] if high else bits + [1]*8
            return trade_trace(delta)
        n = 0
        for x, y in combinations(words(2), 2):
            j = next(i for i in range(2) if x[i] != y[i])
            u, v = list(x), list(y)
            u[j], v[j] = 2, 3
            traces = [trace(z) for z in (x, y, u, v)]
            assert [g for g, _ in traces] == [high, high, not high, not high]
            a, b, c, d = [t for _, t in traces]
            if high:
                a, b, c, d = c, d, a, b
            assert all(s+t <= p+q for s, t, p, q in zip(a, b, c, d, strict=True))
            n += 1
        print("high trades" if high else "low trades", n, "wires per word", len(a))


if __name__ == "__main__":
    check_grids()
    check_trades()
    check_parities()
    check_taps()
    check_coupling(True)
    check_coupling(False)
