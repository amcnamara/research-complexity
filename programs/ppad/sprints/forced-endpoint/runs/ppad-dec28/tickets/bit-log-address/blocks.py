"""Generate fixed Boolean checks for tapes of routed reads.

Layers contain disjoint pairs (minimum destination, maximum destination).
The finite examples use bitonic schedules. The asymptotic theorem supplies
a logarithmic-depth schedule through the same interface.
"""
from functools import partial
from itertools import product
from pathlib import Path
import sys

siblings = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(siblings / "bit-fixed-depth"))
from wider import Wider, Layout, bits, tiles, mux


def bitonic(size):
    assert size >= 2 and size & (size - 1) == 0
    layers = []
    group = 2
    while group <= size:
        stride = group // 2
        while stride:
            layers.append([(i ^ stride, i) if i & group else (i, i ^ stride)
                           for i in range(size) if not i & stride])
            stride //= 2
        group *= 2
    return layers


class Values(Layout):
    """Use the same rule on a concrete prefix rather than on gate IDs."""
    def __init__(self):
        self.negations = {}

    def add(self, op, args):
        assert all(v in (0, 1) for v in args)
        if op == "not":
            return 1 - args[0]
        return int(all(args) if op == "and" else any(args))


class Tape:
    def __init__(self, m, n):
        self.n, self.m = n, m
        self.first = 2 + n
        self.rules, self.banks = [], []

    @property
    def length(self):
        return self.m + len(self.rules)

    def put(self, rule, *args):
        index = self.first + self.length
        self.rules.append(partial(rule, *args))
        return index

    def fill(self, data, x):
        assert len(data) == self.n and len(x) == self.m
        tape, g = [0, 1] + data + x, Values()
        for rule in self.rules:
            tape.append(rule(g, tape))
        return tape


def gather(paths, field, g, tape):
    """A path ends at a record of fixed pin IDs and a list of signed controls."""
    terms = []
    for record, guards in paths:
        terms.append(g.all(tape[record[field]], *(
            tape[p] if swap else g.neg(tape[p]) for p, swap in guards)))
    return g.any(*terms)


def swap_flag(left, right, width, g, tape):
    # Little-endian (kind, address), strict inequality. Omit the payload.
    x = [gather(left, j, g, tape) for j in range(width + 1)]
    y = [gather(right, j, g, tape) for j in range(width + 1)]
    return Layout.lt(g, y, x)


def conditional(flag, when_true, when_false, g, tape):
    return mux(g, tape[flag], tape[when_true], tape[when_false])


def lookup(t, table, names, layers, block):
    size = len(table)
    width = (size - 1).bit_length()
    assert 1 << width == size and block > 0 and len(names) <= size
    assert all(len(name) == width for name in names)
    count = len(names)
    padded = names + [bits(size - 1, width)] * (size - count)
    records = [[0] + bits(j, width) + [v] for j, v in enumerate(table)]
    records += [[1] + name + [0] for name in padded]
    cuts, switches = [], []
    start = t.first + t.length
    for offset in range(0, len(layers), block):
        paths = [[(record, ())] for record in records]
        for layer in layers[offset:offset + block]:
            taken, step = set(), []
            for lo, hi in layer:
                assert 0 <= lo < 2 * size and 0 <= hi < 2 * size
                assert lo != hi and lo not in taken and hi not in taken
                taken.update((lo, hi))
                left, right = paths[lo], paths[hi]
                flag = t.put(swap_flag, left, right, width)
                step.append((lo, hi, flag))

                def extend(source, turn):
                    return [(r, c + ((flag, turn),)) for r, c in source]

                paths[lo] = extend(left, False) + extend(right, True)
                paths[hi] = extend(right, False) + extend(left, True)
            switches.append(step)
        records = [[t.put(gather, choices, j) for j in range(width + 2)]
                   for choices in paths]
        cuts.append(records)
    end = t.first + t.length
    scan, last = [], 0
    for record in records:
        last = t.put(conditional, record[0], last, record[-1])
        scan.append(last)
    answers = scan.copy()
    for step in reversed(switches):
        for lo, hi, flag in step:
            x, y = answers[lo], answers[hi]
            answers[lo] = t.put(conditional, flag, y, x)
            answers[hi] = t.put(conditional, flag, x, y)
    t.banks.append((start, end, switches, cuts, scan, answers))
    return answers[size:size + count]


def table_bit(pin, x, y, g, tape):
    return g.any(*(g.all(tape[pin + i], *g.literals([tape[x], tape[y]], i))
                   for i in range(4)))


def edge_flag(returned, proposed, original, g, tape):
    def same(vec):
        return g.eq([tape[j] for j in original], [tape[j] for j in vec])
    return g.all(same(returned), g.neg(same(proposed)))


class Trace(Tape):
    def __init__(self, m, schedule=bitonic, block=None):
        w = max(1, (m - 1).bit_length())
        super().__init__(m, 2 * m * (2 * w + 4))
        size = 1 << w
        layers = schedule(2 * size)
        self.block = max(3, w.bit_length() - 1) if block is None else block
        x = list(range(self.first, self.first + m))

        def evaluate(z, back):
            rows = [2 + (2 * w + 4) * (i + m * back) for i in range(m)]
            reads = []
            for j in range(2):
                names = [list(range(k + j * w, k + (j + 1) * w)) for k in rows]
                reads.append(lookup(self, z + [0] * (size - m), names, layers, self.block))
            return [self.put(table_bit, k + 2 * w, a, b) for k, a, b in zip(rows, *reads)]

        self.s, self.p = evaluate(x, False), evaluate(x, True)
        self.out = self.put(edge_flag, evaluate(self.s, True), self.s, x)
        self.inc = self.put(edge_flag, evaluate(self.p, False), self.p, x)
        assert len(self.banks) == 8


# Adapted from ../bit-fixed-depth/wider.py. Only the local rule and
# trace constructor change in the moves and signed tile compiler.
def moves(net, trace, addr, data):
    """Big-endian word. Returns forward and backward (present, proposal) pairs."""
    q, m = trace.length, trace.m
    assert len(addr) == 4*q+1 and len(data) == trace.n
    a, b, c, g = addr[:q], addr[q:2*q], addr[2*q:4*q], addr[-1]
    N, A, R, E = net.neg, net.all, net.any, net.same
    imp = lambda f, t: R(N(f), t)
    init = N(g)
    base = A(g, N(c[0]))
    at_zero = A(base, N(R(*a[:m])))
    aa = [0, 1]+data+a
    bb = [0, 1]+data+b
    out_a, in_a, in_b = aa[trace.out], aa[trace.inc], bb[trace.inc]
    first = A(g, c[0], N(c[q]))
    last = A(g, c[q-1])
    tests = [imp(y, x) for x, y in zip(c, c[1:])]
    tests += [imp(init, N(c[q])), imp(first, out_a), imp(last, in_b)]

    def local(tape, pos):
        return trace.rules[pos-m](net, tape)

    # Indexed by mathematical counter position. C_0=1, C_{2q+1}=0.
    C = [1]+c+[0]
    grow_init, grow_b, grow_a, shrink_a, erase_a, erase_b = [], [], [], [], [], []
    for i in range(q):
        j, h = i+1, 2*q-i
        active_a = mux(net, g, N(C[h]), C[j])
        active_b = A(g, C[j])
        tests += [imp(a[i], active_a), imp(b[i], active_b)]
        if i < m:
            va, vb = bb[trace.p[i]], aa[trace.s[i]]
            tests.extend((imp(init, N(a[i])),
                          imp(A(first, active_b), E(b[i], vb)),
                          imp(A(last, active_a), E(a[i], va))))
            start = 0
        else:
            va, vb = local(aa, i), local(bb, i)
            tests += [imp(active_a, E(a[i], va)), imp(active_b, E(b[i], vb))]
            start = va
        add = A(C[j-1], N(C[j]))
        grow_init.append(R(a[i], A(add, start)))
        grow_b.append(R(b[i], A(add, vb)))
        grow_a.append(R(a[i], A(C[h], N(C[h+1]), va)))
        shrink_a.append(A(a[i], N(C[h-1])))
        erase_a.append(A(a[i], C[j+1]))
        erase_b.append(A(b[i], C[j+1]))

    valid = A(*tests)
    forward = A(valid, R(init, c[0], out_a))
    backward = A(valid, R(c[0], at_zero, A(base, in_a)))
    wrap = A(g, c[-1])
    step = A(g, N(c[-1]))
    jump = A(base, in_a, N(at_zero))
    previous = A(g, c[0])
    fa = [R(A(init, u), A(step, v), A(wrap, w))
          for u, v, w in zip(grow_init, shrink_a, b)]
    fb = [A(step, v) for v in grow_b]
    fc = [A(R(step, A(init, N(c[q-1]))), v) for v in C[:-2]]
    ba = [R(A(init, u), A(previous, v), A(at_zero, w))
          for u, v, w in zip(erase_a, grow_a, a)]
    bb_next = [R(A(previous, v), A(jump, w)) for v, w in zip(erase_b, a)]
    bc = [R(A(N(base), v), jump, at_zero if i < q else 0)
          for i, v in enumerate(C[2:])]

    def proposal(flag, changed):
        assert len(changed) == len(addr)
        return flag, [mux(net, flag, v, w) for v, w in zip(changed, addr)]

    return (proposal(forward, fa+fb+fc+[R(g, c[q-1])]),
            proposal(backward, ba+bb_next+bc+[R(previous, jump)]))


class BlockGrid(Wider):
    def __init__(self, original, schedule=bitonic, block=None):
        self.trace = h = Trace(original, schedule, block)
        self.m = m = 4*h.length+1
        self.q, self.local, self.n = m+7, 2, h.n
        self.start = 2+2*self.q+self.n
        self.gates, self.negations = [], {}
        x = list(range(2, 2+self.q))
        y = list(range(2+self.q, 2+2*self.q))
        data = [self.neg(self.neg(k)) for k in range(self.start-self.n, self.start)]
        a = 24 << m
        u, v = self.subtract(x, a), self.subtract(y, 1)
        inside = self.neg(self.any(*(u[m+4:]+v[m+4:])))
        base = self.match(y, 0)
        right = self.lt(bits(a+7, self.q), x)
        i, j = u[4:4+m], v[4:4+m]
        (row, successor), _ = moves(self, h, j[::-1], data)
        _, (col, predecessor) = moves(self, h, i[::-1], data)
        d, e = successor[::-1], predecessor[::-1]
        ij, ji = self.lt(i, j), self.lt(j, i)
        id_, di = self.lt(i, d), self.lt(d, i)
        je, ej = self.lt(j, e), self.lt(e, j)
        source = self.match(i+j, 0)
        n, a3 = self.neg, self.all
        self.ports = [
            (self.any(source, a3(col, ej, n(ij))), a3(col, ij, n(ej))),
            (a3(row, n(id_), ij), a3(row, n(ij), id_)),
            (a3(col, n(ji), je), a3(col, n(je), ji)),
            (a3(row, ji, n(di)), a3(row, di, n(ji))),
        ]
        offset = {(b, c): self.match(u[:4]+v[:4], b+16*c)
                  for b, c in product(range(16), repeat=2)}
        by_label = {1: [], 2: []}
        for word in product((-1, 0, 1), repeat=4):
            if sum(word) and sum(map(abs, word)) != 1:
                continue
            present = self.all(*(bit if w == s else n(bit)
                                 for w, side in zip(word, self.ports)
                                 for s, bit in zip((1, -1), side)))
            tile = tiles.tile(word)
            for label in by_label:
                where = self.any(*(flag for pt, flag in offset.items() if tile[pt] == label))
                by_label[label].append(self.all(present, where))
        self.outputs = [self.any(self.all(base, b), self.all(inside, self.any(*by_label[k])))
                        for k, b in [(1, n(right)), (2, right)]]
