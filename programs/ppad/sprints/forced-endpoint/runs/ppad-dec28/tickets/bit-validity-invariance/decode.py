"""Finite author checks for the local-fibre enclosure and repeated words."""
from collections import Counter
from random import Random


def bit(code, a, b):
    return (code >> (2*a+b)) & 1


def evaluate(n, gates, root, x):
    f = [(x >> j) & 1 for j in range(n)] + [0, 1]
    for code, a, b in gates:
        f.append(bit(code, f[a], f[b]))
    return f[root]


# Record a set of assignments by (size, positions ever 0, positions ever 1).
none = (0, 0, 0)
unit = (1, 0, 0)


def union(a, b):
    return a[0]+b[0], a[1] | b[1], a[2] | b[2]


def multiply(a, b):
    if not (a[0] and b[0]):
        return none
    assert not ((a[1] | a[2]) & (b[1] | b[2]))
    return a[0]*b[0], a[1] | b[1], a[2] | b[2]


def combine(code, left, right):
    result = [none, none]
    for i in (0, 1):
        for j in (0, 1):
            k = bit(code, i, j)
            result[k] = union(result[k], multiply(left[i], right[j]))
    return result


def bound(n, q, D):
    L = (D-1).bit_length()
    return L+(10*(q+1-n+L)+2)*(L+1)


def enclosure(n, gates, root, D):
    edges = {n+2+i: gate for i, gate in enumerate(gates)}
    uses = Counter({root: 1})
    for i in reversed(edges):
        if i in uses:
            uses.update(edges[i][1:])
    roots = [i for i in uses if i == root or uses[i] > 1]
    unused = sum(i not in uses for i in range(n))
    if (1 << unused) > D:
        return None

    # Traverse each cut tree. A result is an ordinary table or a pair
    # of such tables indexed by the bit starting the current stretch.
    free = ([unit, none], [none, unit])
    blocks = []

    def visit(i, top=False):
        if not top and uses[i] > 1:
            return True, free
        if i < n:
            return False, [(1, 1 << i, 0), (1, 0, 1 << i)]
        if i < n+2:
            return False, free[i-n]
        code, a, b = edges[i]
        ma, left = visit(a)
        mb, right = visit(b)
        if ma and mb:
            blocks.extend([left, right])
            return True, free
        if not ma and not mb:
            return False, combine(code, left, right)
        return True, [combine(code, left[v] if ma else left, right[v] if mb else right)
                      for v in (0, 1)]

    for r in roots:
        marked, table = visit(r, True)
        blocks.append(table if marked else [table])

    may0 = may1 = 0
    for block in blocks:
        allowed = none
        for row in block:
            for rec in row:
                if 0 < rec[0] <= D:
                    allowed = union(allowed, rec)
        if not allowed[0]:
            return None
        assert not ((may0 | may1) & (allowed[1] | allowed[2]))
        may0 |= allowed[1]
        may1 |= allowed[2]
    assert (may0 | may1).bit_count() == n-unused
    return may0 ^ may1, may1 & ~may0


def small(rng):
    count = 0
    for n in range(1, 9):
        for _ in range(500):
            gates = [(rng.randrange(16), rng.randrange(i), rng.randrange(i))
                     for i in range(n+2, n+2+rng.randrange(22))]
            root = rng.choice([rng.randrange(n+2+len(gates)), n+1+len(gates)])
            vals = [evaluate(n, gates, root, x) for x in range(1 << n)]
            for b in (0, 1):
                t = vals.count(b)
                if not t:
                    continue
                D = rng.choice([t, t+1, t, t+2])
                fixed, value = enclosure(n, gates, root, D)
                assert n-fixed.bit_count() <= bound(n, len(gates), D)
                assert all(x & fixed == value for x, bitval in enumerate(vals) if bitval == b)
                count += 1
    return count


def repeated(rng):
    count = 0
    for m in range(1, 9):
        for _ in range(12):
            extra = rng.randrange(3)
            h = bound(2, 1+2*extra, 1)+1
            n = h*m
            row = rng.randrange(1 << m)
            x = sum(((row >> (j//h)) & 1) << j for j in range(n))
            gates = []
            wires = [(j, (x >> j) & 1) for j in range(n)]
            for _ in range(extra):
                i, a = wires.pop()
                gates.append((9, i, i))
                # Keep a repeated-endpoint tautology as an extra input.
                wires.extend([(i, a), (n+1+len(gates), 1)])
            while len(wires) > 1:
                i, a = wires.pop(rng.randrange(len(wires)))
                j, b = wires.pop(rng.randrange(len(wires)))
                out = rng.randrange(2)
                gates.append(((1 << (2*a+b)) ^ (0 if out else 15), i, j))
                wires.append((n+1+len(gates), out))
            root, target = wires.pop()
            assert evaluate(n, gates, root, x) == target
            fixed, value = enclosure(n, gates, root, 1)
            assert h > bound(n, len(gates), 1)
            assert x & fixed == value
            decoded = 0
            for j in range(m):
                mask = ((1 << h)-1) << (j*h)
                assert fixed & mask
                decoded |= bool(value & mask) << j
            assert decoded == row
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    rng = Random(2928)
    print("small fibres", small(rng), "repeated encodings", repeated(rng))
