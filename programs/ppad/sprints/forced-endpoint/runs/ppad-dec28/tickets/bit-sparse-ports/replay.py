"""Finite audits of the sparse geometry. Run with python3 -B replay.py."""

from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path

# Published list format, arithmetic and tiny table fixtures from the parent.
parent = run_path(str(Path(__file__).resolve().parents[1]/"bit-succinct-seam"/"replay.py"))
Gates, bits, table = (parent[k] for k in ("ListOfGates", "bits", "table"))


def printed(values, shift, fixed):
    # value 0 is absent. Positive and negative values specify opposite orientations.
    m = len(values)
    s, w = 36*m, 72*m
    p, q = bits(2*w), bits(w)
    src, outputs = table(values, signed=True)
    c = Gates(p+q)
    x, y = c.inputs[:p], c.inputs[p:]
    z, a = c.copy(src, y[2:2+src.i], outputs)
    block = y[2+src.i:]
    assert len(block) == 5
    selected = c.gate("0111", c.equal(block, 0), c.equal(block, shift))
    on_wall = c.gate("0001", c.equal(x, w), selected)
    hi = c.gate("1110", on_wall, c.gate("0001", y[1], a))
    lo = c.gate("0110", z, y[0])
    if fixed:
        def at(d):
            return c.gate("0001", c.equal(x, w-s//2+d), c.equal(y, s//2+d))
        sw, ne = at(0), at(1)
        hi = c.gate("0010", hi, c.gate("0111", sw, ne))
        lo = c.gate("0111", ne, c.gate("0010", lo, sw))
    assert len(c.gates) == len(src.gates)+p+15+int(fixed)*(2*p+2*q+6)
    code = c.serial([hi, lo])
    return Gates.read(code, 2)


def label_map(values, shift, fixed):
    s, w = 36*len(values), 72*len(values)
    labels = {(w-1, 0): 0, (w, 0): 1}
    if fixed:
        labels[w-s//2, s//2] = 0
        labels[w-s//2+1, s//2+1] = 1
    for i, v in enumerate(values):
        if not v:
            continue
        y = 4*i+2
        if shift == 0:
            # One inserted cancelling pair, entirely in the left half.
            labels[s, s+y] = 0
            for dx, dy in ((0, 1), (1, 1), (1, 0), (0, -1)):
                labels[s+dx, s+y+dy] = 1
        else:
            for j in (y, y+4*len(values)*shift):
                labels[w, j] = int(v == 1)
                labels[w, j+1] = int(v == -1)
    return labels


def rim(x, y, s):
    return ([(x+j, y) for j in range(s)] + [(x+s, y+j) for j in range(s)]
            + [(x+s-j, y+s) for j in range(s)] + [(x, y+s-j) for j in range(s)])


def inspect(values, shift, fixed):
    m = len(values)
    s, w = 36*m, 72*m
    labels = label_map(values, shift, fixed)
    if shift:
        c, outputs = printed(values, shift, fixed)
        p = bits(2*w)
        # Exhaust every possible active row and the entire horizontal comparator.
        # For m=1 also check the codes at every interior vertex.
        for y in range(1, w):
            special = {w, w-s//2, w-s//2+1, 1, 2*w-1}
            xs = range(1, 2*w) if m == 1 or y == 2 else special
            for x in xs:
                h, l = c.evaluate(x+(y << p), outputs)
                assert (2 if h else l) == labels.get((x, y), 2)

    assert {p: v for p, v in labels.items() if p[0] in (0, 2*w) or p[1] in (0, w)} == {
        (w-1, 0): 0, (w, 0): 1}
    net, port_counts, occupied = {}, {}, set()
    for i, j in product(range(4), range(2)):
        ring = rim(i*s, j*s, s)
        ports = []
        for u, v in zip(ring, ring[1:]+ring[:1]):
            edge = labels.get(u, 2), labels.get(v, 2)
            if edge in ((0, 1), (1, 0)):
                ports.append(1 if edge == (0, 1) else -1)
        net[i, j], port_counts[i, j] = sum(ports), len(ports)
    # All cells meeting a non-background vertex, including diagonal neighbors.
    cells = {(x-dx, y-dy) for x, y in labels for dx, dy in product(range(2), repeat=2)
             if 0 <= x-dx < 2*w and 0 <= y-dy < w}
    totals, full = Counter(), {}
    for x, y in cells:
        sw, se, ne, nw = (labels.get(p, 2) for p in
                          ((x, y), (x+1, y), (x+1, y+1), (x, y+1)))
        for k, tri in enumerate(((sw, se, ne), (sw, ne, nw))):
            if len(set(tri)) == 3:
                sign = 1 if (tri[1]-tri[0]) % 3 == 1 else -1
                box = (x//s, y//s)
                totals[box] += sign
                occupied.add(box)
                full[x, y, k] = tri
    assert full[w-1, 0, 0] == (0, 1, 2)
    if fixed:
        assert full[w-s//2, s//2, 0] == (0, 2, 1)
        assert full[w-s//2, s//2, 1] == (0, 1, 2)
    assert all(totals[box] == net[box] for box in net)
    assert sum(net.values()) == 1
    right = sum(z for (i, j), z in net.items() if i >= 2)
    assert right == (2*sum(values) if shift else 0)
    for side in (0, 1):
        signs = {z > 0 for (i, j), z in net.items() if z and (i >= 2) == bool(side)}
        assert len(signs) <= 1
    radius = int(shift != 1)
    for i, j in occupied:
        assert any((i >= 2) == (a >= 2) and max(abs(i-a), abs(j-b)) <= radius and z
                   for (a, b), z in net.items())
    active = any(values)
    expected = Counter({(1, 0): 1})
    if active:
        if shift == 0:
            expected.update({(0, 1): 2, (1, 1): 2})
            assert (0, 1) in occupied and (1, 1) not in occupied
        else:
            for j in (0, int(shift == 9)):
                expected.update({(1, j): 1, (2, j): 1})
    assert Counter(port_counts) == expected
    assert len(full) == 1+2*int(fixed)+int(active)*(4 if shift else 2)
    assert max(port_counts.values()) <= (3 if shift == 1 else 2)
    return tuple(port_counts.values()), len(full), right > 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    for shift in (0, 1, 9):
        total = triangles = 0
        for m, fixed in product((1, 2, 4, 8), (False, True)):
            counts = set()
            for i in range(-1, m):
                for v in ((1, -1) if i >= 0 and shift else (1,)):
                    values = tuple(v if i == j else 0 for j in range(m))
                    profile, num, decision = inspect(values, shift, fixed)
                    if i >= 0:
                        counts.add(profile)
                    assert decision == (i >= 0 and shift > 0 and v == 1)
                    total += 1
                    triangles += num
            assert len(counts) == 1
        print("shift", shift, total, "boards,", triangles, "full faces")
