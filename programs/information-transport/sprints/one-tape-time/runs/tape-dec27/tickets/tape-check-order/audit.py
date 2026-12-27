"""Structural tests for the order CHECK, independent of the parent code."""
from collections import Counter, defaultdict
from itertools import product
from math import isqrt


def words(n):
    return product((0, 1), repeat=n)


def forward(m, kind):
    """Map a source index to its physical destination."""
    k = isqrt(m // 5)
    out = []
    for i in range(m):
        if kind == "reverse":
            out.append(m - 1 - i)
        elif kind == "same" or i >= 5*k*k:
            out.append(i)
        else:
            v, j = divmod(i, 5)
            a, b = divmod(v, k)
            x = (a + (0, 2*b, 2*b+1, 0, 0)[j]) % k
            y = (b + (0, 0, 0, 2*a, 2*a+1)[j]) % k
            out.append(5*(k*x+y) + j)
    assert sorted(out) == list(range(m))
    return tuple(out)


def read_at(m, kind):
    """Independently undo the shear at each destination."""
    if kind == "reverse":
        return tuple(reversed(range(m)))
    if kind == "same":
        return tuple(range(m))
    k = 0
    end = 0
    while end + 5*(2*k+1) <= m:
        end += 5*(2*k+1)
        k += 1
    out = []
    for a, b in product(range(k), repeat=2):
        out.append(5*(k*a+b))
        for extra in (0, 1):
            out.append(5*(k*((a-2*b-extra) % k)+b)+1+extra)
        for extra in (0, 1):
            out.append(5*(k*a+(b-2*a-extra) % k)+3+extra)
    return tuple(out) + tuple(range(end, m))


KINDS = ("shear", "same", "reverse")


def matrices():
    cuts = entries = 0
    for m in list(range(1, 56)) + [79, 80, 81, 124, 125, 126, 179, 180, 181]:
        identity = tuple(range(m))
        for kind in KINDS:
            f, inv = forward(m, kind), read_at(m, kind)
            assert tuple(inv[i] for i in f) == identity
            triples = {(i, m+f[i], 2*m+i) for i in identity}
            for t in range(3*m+1):
                # Send the entire input to an identity-test input.
                a, b = (identity, f) if t <= m or t >= 2*m else (inv, identity)
                perm = a + tuple(m+i for i in b) + tuple(2*m+i for i in a)
                assert sorted(perm[:t]) == list(range(t))
                assert sorted(perm[t:]) == list(range(t, 3*m))
                assert set(zip(perm, perm[m:], perm[2*m:])) == triples
                cuts += 1
                if m > 5:
                    continue
                rows, cols = Counter(), Counter()
                for z in words(3*m):
                    ok = all(z[i] == z[j] == z[l] for i, j, l in triples)
                    y = tuple(z[i] for i in perm)
                    assert ok == (y[:m] == y[m:2*m] == y[2*m:])
                    rows[z[:t]] += int(ok)
                    cols[z[t:]] += int(ok)
                    entries += 1
                for side, length in ((rows, t), (cols, 3*m-t)):
                    live = 1 << min(m, length)
                    degrees = Counter(side.values())
                    assert len(side) == 1 << length
                    assert degrees[0] == (1 << length)-live
                    assert degrees[(1 << m)//live] == live
    print("symbolic cuts", cuts, "explicit entries", entries)


def scan(z, kind):
    # Functional replay of the header and three bounded scans. The tuple
    # bounds represent sentinels, not a running-time simulation.
    it = iter(z)
    cells = []
    for bit in it:
        if not bit:
            break
        cells.append(None)
    else:
        return False
    if not cells:
        return False
    for i in range(len(cells)):
        cells[i] = next(it, None)
        if cells[i] is None:
            return False
    for i in read_at(len(cells), kind):
        if next(it, None) != cells[i]:
            return False
    for value in cells:
        if next(it, None) != value:
            return False
    return next(it, None) is None


def legal(x, kind):
    m = len(x)
    mid = [None]*m
    for i, j in enumerate(forward(m, kind)):
        mid[j] = x[i]
    return (1,)*m + (0,) + x + tuple(mid) + x


def syntax():
    tested = errors = seeds = 0
    for kind in KINDS:
        valid = {legal(x, kind) for m in range(1, 4) for x in words(m)}
        for n in range(15):
            for z in words(n):
                assert scan(z, kind) == (z in valid)
                tested += 1
        for m in (1, 4, 5, 6, 19, 20, 21, 44, 45, 46, 79, 80, 81):
            for i in range(m):
                z = legal(tuple(int(j == i) for j in range(m)), kind)
                assert scan(z, kind)
                seeds += 1
            for x in ((0,)*m, (1,)*m, tuple((i*i//3+i) % 2 for i in range(m))):
                z = legal(x, kind)
                assert scan(z, kind)
                for p in range(len(z)):
                    # Same length fixes the header. A lone flip cannot
                    # preserve even one full equality triple.
                    assert not scan(z[:p] + (1-z[p],) + z[p+1:], kind)
                    assert not scan(z[:p], kind)
                    errors += 2
                for bit in (0, 1):
                    assert not scan(z + (bit,), kind)
                    errors += 1
    print("all binary words through length 14 x three orders", tested,
          "basis seeds", seeds, "malformed or one-flip variants", errors)


def frequencies():
    images = 0
    for k in range(1, 129):
        seen = set()
        b = k//8
        for x, y in product(range(-b, b+1), repeat=2):
            if x == 0 and y == 0:
                continue
            for sign in (-1, 1):
                u, v = (x, y+sign*2*x) if abs(x) >= abs(y) else (x+sign*2*y, y)
                assert max(abs(2*u), abs(2*v)) < k
                target = (u % k, v % k)
                assert target != (0, 0) and target not in seen
                seen.add(target)
        assert len(seen) == 2*((2*b+1)**2-1)
        images += len(seen)
    # Taking both diagonals in both cones permits a collision at k=8.
    x, y = 1, 1
    u, v = -1, -1
    assert (x, y-2*x) == (u-2*v, v)
    print("distinct low-frequency images by modulus", images)


def toy(z, width, cap):
    """Eight-bit equality, three copies. The step number is a finite state.
    Crossing on a held input, simultaneous marking and crossing, and work
    after the endmarker are deliberate. The header here is already fixed.
    """
    m = 8
    assert len(z) == 3*m
    tape = [0]*m
    stages = Counter()
    used = Counter()
    labels, events = [], []
    head = i = pc = 0

    def step(move, advance, store=False):
        nonlocal i, head, pc
        old = head
        tile = old//width
        if store:
            tape[old] = z[i]
        marked = False
        if advance:
            labels.append((tile, stages[tile]))
            used[tile] += 1
            if used[tile] == cap:
                stages[tile] += 1
                used[tile] = 0
                marked = True
        head += move
        i += int(advance)
        pc += 1
        cross = head//width - tile
        if cross or marked:
            start = width*tile
            image = tuple(tape[start:start+width]) if marked else None
            off = head % width if marked and not cross else None
            events.append((cross, marked, pc, i, off, z[i] if i < len(z) else None, image))

    for block in range(3):
        for pos in range(m):
            assert head == pos
            if block and tape[pos] != z[i]:
                return None
            if block == 1 and pos % 2 and pos+1 < m:
                step(1, False)  # check here but consume at the next cell
                step(0, True)
            else:
                step(int(pos+1 < m), True, store=(block == 0))
        while head:
            step(-1, False)
    return tuple(events), tuple(labels)


def crossings():
    kinds = ("complete", "omit symbol", "omit image")
    checked = Counter()
    invalid = Counter()
    distinct = combined = 0
    for width, cap in product((2, 4), (2, 3, 4, 7, 25)):
        groups = {kind: defaultdict(list) for kind in kinds}
        for x in words(8):
            z = x*3
            events, labels = toy(z, width, cap)
            assert max(Counter(labels).values()) <= cap
            assert sum(a != b for a, b in zip(labels, labels[1:])) <= len(events)
            combined += sum(c != 0 and mark for c, mark, *_ in events)
            assert any(e[3] == len(z) and e[0] for e in events)
            for kind in kinds:
                key = tuple(e[:5] + (None if kind == "omit symbol" else e[5],
                                     None if kind == "omit image" else e[6])
                            for e in events)
                groups[kind][key].append((z, labels))
        for kind in kinds:
            for record, group in groups[kind].items():
                labels = group[0][1]
                assert all(ls == labels for _, ls in group)
                # Pick a single label from the first donor, all other
                # labels from the second. Check every ordered distinct pair.
                for tag in set(labels):
                    indices = [i for i, label in enumerate(labels) if label == tag]
                    for (z, _), (other, _) in product(group, repeat=2):
                        if z == other:
                            continue
                        mixed = list(other)
                        for i in indices:
                            mixed[i] = z[i]
                        mixed = tuple(mixed)
                        checked[kind] += 1
                        ok = mixed[:8] == mixed[8:16] == mixed[16:]
                        invalid[kind] += int(not ok)
                        if kind == "complete":
                            assert ok and toy(mixed, width, cap)[0] == record
                            distinct += int(mixed != z and mixed != other)
    assert combined and distinct and not invalid["complete"]
    assert invalid["omit symbol"] and invalid["omit image"]
    print("splices", dict(checked), "failed", dict(invalid))
    print("new valid words counted with multiplicity", distinct,
          "simultaneous boundary events", combined)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    frequencies()
    matrices()
    syntax()
    crossings()
