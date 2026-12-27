"""Finite controls for the fractional sweep inequality. Python standard library only."""

from collections import Counter
from itertools import pairwise, product


def joint_choices():
    # A free product, then a common donor, then overlapping coordinates.
    words = ("00", "11")
    loose = {a[0] + b[1] for a, b in product(words, repeat=2)}
    tied = {a[0] + a[1] for a in words}
    pairs = ["".join(bits) for bits in product("01", repeat=2)]
    overlap = {a + b[1] for a, b in product(pairs, repeat=2) if a[1] == b[0]}
    assert (len(loose), len(tied), len(pairs)**2, len(overlap)) == (4, 2, 16, 8)

    # At fixed length 2, consume bit one, compare on a stall, forget it.
    # Stall again and cross to blank cell 1. Then consume the pending bit.
    def boundary(w, keep_symbol):
        if w[0] != w[1]:
            return None
        # time, states before/after, work positions, cursors, unchanged bit
        data = (2, "equal", "next", 0, 1, 1, 1, 0)
        return data + ((w[1],) if keep_symbol else ())

    def splice(keep_symbol):
        return {a[0] + b[1] for a, b in product(words, repeat=2)
                if boundary(a, keep_symbol) == boundary(b, keep_symbol)}

    assert splice(False) == loose and splice(True) == tied
    assert {w for w in splice(False) if boundary(w, True) is None} == {"01", "10"}
    print("disjoint 4, tied 2, overlaps 16 -> 8, false splices without symbol 2")


def distance(a, b):
    # Fill missing ownership with the dummy and use half the L1 distance.
    norm = abs(sum(a) - sum(b)) + sum(abs(x-y) for x, y in zip(a, b))
    assert norm % 2 == 0
    return norm // 2


def edges(rows, width):
    horiz = [(i-1, i) for i in range(rows*width) if i % width]
    vert = [(i-width, i) for i in range(width, rows*width)]
    return horiz, vert


def exhaustive(rows, width, labels, denom):
    # Every integer mass vector in units 1/denom, including unassigned mass.
    choices = [p for p in product(range(denom+1), repeat=labels) if sum(p) <= denom]
    dist = {(a, b): distance(a, b) for a, b in product(choices, repeat=2)}
    horiz, vert = edges(rows, width)
    masks = []
    for bits in product((0, 1), repeat=rows*width):
        c = max(sum(bits[i:i+width]) for i in range(0, len(bits), width))
        if sum(bits) > width:
            masks.append((c, [i for i, b in enumerate(bits) if b]))
        # Smaller masks are automatically covered by the single catalogue debit.
    cases = tight = 0
    for grid in product(choices, repeat=rows*width):
        x = sum(dist[grid[i], grid[j]] for i, j in horiz)
        v = sum(dist[grid[i], grid[j]] for i, j in vert)
        for c, seen in masks:
            # H = width. The best credit takes the H largest weights per label.
            demand = sum(sum(sorted((grid[i][z] for i in seen), reverse=True)[:width])
                         for z in range(labels))
            bound = denom*width + c*x + v
            assert demand <= bound
            tight += demand == bound and x+v > 0
            cases += 1
    assert tight
    print(f"{rows}x{width}, {labels} labels in units 1/{denom}: {cases} checks,"
          f" {tight} tight with a change")


def deletions():
    # Four two-cell sweeps, one consumption per sweep, cap two per label.
    horiz, vert = edges(4, 2)
    consume = (0, 3, 4, 7)  # first cell in the direction of each traversal
    turns = [(1, 3), (2, 4), (5, 7)]
    for grid, expected in [("AB"*4, (4, 0)), ("AAAABBBB", (1, 2))]:
        demand = sum(min(2, v) for v in Counter(grid[i] for i in consume).values())
        x = sum(grid[i] != grid[j] for i, j in horiz + turns)
        v = sum(grid[i] != grid[j] for i, j in vert)
        assert (x, v) == expected
        assert 2 + min(x, v) < demand <= 2 + x + v
    print("both port and cell charges necessary, even billing turns")


def calibration(path, h, c):
    # Each pair gives old work position and the input advance (0 for a stall).
    b = h // 2
    n = sum(a for _, a in path)
    shifts = []
    for off in range(b):
        local = Counter()
        labels = []
        last = {}
        vertical = 0
        payload = Counter()
        for cell, adv in path:
            region = (cell+off)//b
            label = (region, local[region]//h)
            vertical += cell in last and last[cell] != label
            last[cell] = label
            labels.append(label)
            local[region] += adv
            payload[label] += adv
        crossings = sum(x[0] != y[0] for x, y in pairwise(labels))
        switches = sum(x != y for x, y in pairwise(labels))
        assert switches <= crossings + n//h and vertical <= b*(n//h)
        assert sum(min(h, v) for v in payload.values()) == n
        shifts.append((crossings, switches, vertical))
    assert sum(x for x, _, _ in shifts) == sum(p != q for (p, _), (q, _) in pairwise(path))
    x, ports, changes = min(shifts)
    assert x*b <= len(path)
    if h >= 4*c and n >= 8*h and 32*c*len(path) < n*h:
        assert h + c*ports + changes < n
        return 1
    return 0


def check_tiles():
    count = 0
    for increments in product((-1, 0, 1), repeat=5):
        cells = [0]
        for inc in increments:
            cells.append(cells[-1] + inc)
        for bits in product((0, 1), repeat=6):
            calibration(list(zip(cells, bits)), 4, 1)
            count += 1
    long = 0
    for span in (1, 31, 64, 127, 512):
        for period in (1, 2, 3):
            def position(t):
                return min(t % (2*span), 2*span - 1 - t % (2*span))
            path = [(position(t), int(t % period == 0)) for t in range(1024*period)]
            long += calibration(path, 128, 1)
    assert long == 15
    print(f"{count} short paths and {long} strict reverse tests")


def record_prices():
    """Check both ends of the finite range, floor boundaries and powers of two."""
    probes = 0
    for n in (*range(8, 160), 256, 512, 1024, 4096):
        N = 1 << n
        low, high = (1 << 17)*n, N//64
        budgets = {low+i for i in range(65)} | {high-i for i in range(65)}
        budgets |= {1 << i for i in range(20, min(n, 130))}
        for h in sorted(budgets):
            if not low <= h <= high:
                continue
            b = h//32
            k, limit = 16*b, N*b//(4096*n)
            steps = limit + N
            u, v = steps//b, N//k
            W = 3*n
            bill = 6*W+n+1 + 2*(11*W+n+1)*(u+v) + 2*(W+b)*v
            assert b >= 4096*n and k <= h//2 and h//2 >= n+2
            assert (1 << W) >= max(N+1, steps+1, b, 3)
            assert N*(steps+1)*(N+1) <= 1 << (3*W)
            assert 4096*n*u <= 2*N and 4096*n*v <= N and 16*b*v <= N
            assert 4096*(h+bill) <= 812*N and h+bill < N
            assert (limit+1)*(1 << 18)*n > N*h
            probes += 1
            if n == 32 and h == 1 << 25:
                assert (h+bill, limit, u, v) == (651322465, 8*N, 36864, 256)
    print(f"{probes} finite price checks")


if __name__ == "__main__":
    joint_choices()
    deletions()
    exhaustive(3, 2, 2, 2)
    exhaustive(2, 2, 3, 2)
    check_tiles()
    record_prices()
