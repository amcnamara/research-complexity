"""Structural tests for the two positive circuits in bottom.md (standard library)."""

from fractions import Fraction
from functools import cache
from itertools import permutations, product


def columns(bits):
    """Packed truth-table columns, low bit = empty input."""
    ones = (1 << (1 << bits)) - 1
    return [ones // ((1 << (1 << i)) + 1) << (1 << i) for i in range(bits)]


class Packed:
    """Evaluate each binary gate as emitted, retaining just the current layers."""

    def __init__(self, bits):
        self.inputs = columns(bits)
        self.zero, self.one = 0, (1 << (1 << bits)) - 1
        self.gates = 0

    def both(self, a, b):
        self.gates += 1
        return a & b

    def either(self, a, b):
        self.gates += 1
        return a | b


class Net:
    """Literal binary gates with IDs for the two constants and the input bits."""

    def __init__(self, bits):
        self.inputs = list(range(bits))
        self.zero, self.one = bits, bits + 1
        self.ops = []

    def both(self, a, b):
        self.ops.append(("&", a, b))
        return self.one + len(self.ops)

    def either(self, a, b):
        self.ops.append(("|", a, b))
        return self.one + len(self.ops)

    def replay(self, wire):
        # Release packed values after last use.
        bits = len(self.inputs)
        values = columns(bits) + [0, (1 << (1 << bits)) - 1]
        last = [0] * (len(values) + len(self.ops))
        for i, (op, a, b) in enumerate(self.ops, len(values)):
            assert op in ("&", "|") and 0 <= a < i and 0 <= b < i
            last[a] = last[b] = i
        last[wire] = len(last)
        for op, a, b in self.ops:
            i = len(values)
            values.append(values[a] & values[b] if op == "&" else values[a] | values[b])
            if last[a] == i:
                values[a] = None
            if last[b] == i:
                values[b] = None
        return values[wire]


def combine(c, a, b, parity):
    zero = c.both(a[0], b[0])
    if parity:
        zero = c.either(zero, c.both(a[1], b[1]))
    one = c.either(c.both(a[0], b[1]), c.both(a[1], b[0]))
    return zero, one


def summary(c, domains, scopes, update):
    """Each check is (edge indices, parity mode, required count or residue)."""
    guard = c.one
    new = list(domains)
    for ids, parity, rhs in scopes:
        prefix = [(c.one, c.zero)]
        for i in ids:
            prefix.append(combine(c, prefix[-1], domains[i], parity))
        if not update:
            guard = c.both(guard, prefix[-1][rhs])
            continue
        suffix = c.one, c.zero
        for j in reversed(range(len(ids))):
            i = ids[j]
            omitted = combine(c, prefix[j], suffix, parity)
            # An exactly-one check always has rhs = 1.
            new[i] = (c.both(new[i][0], omitted[rhs]),
                      c.both(new[i][1], omitted[1-rhs]))
            suffix = combine(c, domains[i], suffix, parity)
    if not update:
        for a, b in domains:
            guard = c.both(guard, c.either(a, b))
    return new, guard


def close(c, domains, checks):
    for _ in range(2 * len(domains)):
        domains, _ = summary(c, domains, checks, True)
    return summary(c, domains, checks, False)


def build(c, n, edges, parity, schedules):
    nbits = len(c.inputs)
    assert len(set(edges)) == len(edges) and len(edges) >= nbits
    allowed = c.inputs + [c.one] * (len(edges) - nbits)
    vertices = [([i for i, pair in enumerate(edges) if pair[shore] == v], parity, 1)
                for shore in range(2) for v in range(n)]
    base, guard = close(c, [(c.one, x) for x in allowed], vertices)
    result, partials = guard, []
    for schedule in schedules:
        assert all(len(set(ids)) == len(ids) for ids in schedule)
        success = c.zero
        for word in product((0, 1), repeat=len(schedule)):
            checks = vertices + [(ids, True, v) for ids, v in zip(schedule, word)]
            _, branch = close(c, base, checks)
            success = c.either(success, branch)
        result = c.both(result, success)
        partials.append(c.both(guard, success))
    return guard, partials, result


def reference(n, edges, bits, cap):
    """Independent labels via component mergers and permutation containment."""
    assert bits == len(edges)
    masks = [sum(1 << edges.index((i, j)) for i, j in enumerate(p))
             for p in permutations(range(n)) if all((i, j) in edges for i, j in enumerate(p))]
    tables = [bytearray(((1 << bits) + 7) // 8) for _ in range(3)]
    for x in range(1 << bits):
        labels = list(range(2*n))
        for e, (i, j) in enumerate(edges):
            if (x >> e) & 1:
                a, b = labels[i], labels[n+j]
                labels = [a if s == b else s for s in labels]
        groups = set(labels)
        flags = (any(x & m == m for m in masks),
                 all(labels.count(g) % 2 == 0 for g in groups),
                 x.bit_count() - 2*n + len(groups) <= cap)
        for out, v in zip(tables, flags):
            if v:
                out[x // 8] |= 1 << (x % 8)
    return tuple(int.from_bytes(v, "little") for v in tables)


def test(n, edges, truth, schedules, gadget=False):
    bits = 13 if gadget else n*n
    under = truth[2]
    print(f"side {n}, {under.bit_count()} under cap among {1 << bits} inputs")
    for parity, yes in enumerate(truth[:2]):
        c = Packed(bits)
        guard, parts, result = build(c, n, edges, parity, schedules)
        assert result & yes == yes
        assert not (result ^ yes) & under
        if gadget:
            # Graph with the bridge off and all twelve core edges on.
            bad = 1 << ((1 << 12) - 1)
            assert under & bad and guard & bad and not yes & bad
            assert parts[0] & bad and not parts[-1] & bad
        net = Net(bits)
        *_, output = build(net, n, edges, parity, schedules)
        assert net.replay(output) == result and c.gates == len(net.ops)
        errors = [(x & under & ~yes).bit_count() for x in [guard, *parts, result]]
        print(" EVEN" if parity else " PM", c.gates, "gates, false positives", errors)


def stretched():
    # Two imbalanced complete blocks plus one optional bridge.
    core = list(product(range(3), range(2))) + list(product(range(3, 5), range(2, 5)))
    core.append((0, 2))
    truth = reference(5, core, 13, 4)
    assert truth[2].bit_count() == 8192
    edges = list(core)
    # Replace (0,0) by an 11-edge path, the first incidence controlled by its bit.
    edges[0] = (0, 5)
    for i in range(5, 10):
        edges.extend([(i, i), (i, i+1 if i < 9 else 0)])
    # Attach 12 vertices in a path at row 1. Pairing the tail is forced.
    for i in range(10, 16):
        edges.extend([(1 if i == 10 else i-1, i), (i, i)])
    assert len(edges) == 35
    # The first schedule misses the obstruction. The last uses an internal
    # edge of the already oriented path in its second parity.
    schedules = [[list(range(12))], [[0]], [[0], [13, 2]]]
    test(16, edges, truth, schedules, gadget=True)


@cache
def probability(classes):
    """Exact probability the adaptive inspections succeed on a fresh table."""
    if not classes:
        return Fraction(1)
    m = sum(classes)
    scale = (m-1).bit_length()
    p = Fraction(1, 1 << scale)
    hit = p * (1-p)**(m-1)
    total = Fraction(0)
    for i, size in enumerate(classes):
        rest = classes[:i] + classes[i+1:]
        if rest:
            assert (sum(rest)-1).bit_length() <= scale
        total += size * hit * probability(rest)
    return total


def partitions(total, least=1):
    if total == 0:
        yield ()
    for size in range(least, total+1):
        for tail in partitions(total-size, size):
            yield (size,) + tail


def table_check():
    groups = [part for m in range(21) for part in partitions(m)]
    groups += [(1, 2, 4, 8, 16, 32, 64, 128), (1, 1, 1, 1, 1, 255)]
    for part in groups:
        assert Fraction(1, 4**len(part)) <= probability(part) <= 1
    print(len(groups), "class profiles satisfy the table bound")


if __name__ == "__main__":
    table_check()
    for side in range(1, 5):
        full = list(product(range(side), repeat=2))
        labels = reference(side, full, side*side, side.bit_length()-1)
        tests = [[[]], [[0], list(range(side*side))]]
        test(side, full, labels, tests)
    stretched()
