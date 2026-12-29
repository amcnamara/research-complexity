"""Fixed gates for the changed placement. A length specifies every connection."""
from itertools import product
from pathlib import Path
import sys

siblings = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(siblings / d) for d in ("bit-shallow-labels", "bit-layout-size")]
from layout import Layout, bits, tiles
from grid import Grid
from routers import mux, sorted_reads


class Trace(Layout):
    """IDs in order: constants, description, m input bits, bounded gates."""
    def __init__(self, m, toy=False):
        h = max(1, (m-1).bit_length())
        self.n = 0 if toy else 2*m*(2*h+4)
        self.start = 2 + self.n + m
        self.m, self.gates, self.negations = m, [], {}
        self.cache = {}
        self.first = 2+self.n
        x = list(range(self.first, self.start))
        if toy:
            assert m == 1
            # Single edge 0 -> 1. Neighbour words need only be right when flagged.
            self.s = self.p = [self.neg(x[0])]
            self.out, self.inc = self.s[0], x[0]
        else:
            def evaluate(z, back):
                rows = [2+(2*h+4)*(i+m*back) for i in range(m)]
                size = 1 << h
                read = []
                for j in range(2):
                    queries = [[1] + list(range(k+j*h, k+(j+1)*h)) for k in rows]
                    queries.extend([[0]*(h+1)]*(size-m))
                    read.append(sorted_reads(self, z+[0]*(size-m), queries))
                return [self.any(*(self.all(k+2*h+r, *self.literals([a, b], r))
                                   for r in range(4)))
                        for k, a, b in zip(rows, *read)]
            self.s, self.p = evaluate(x, False), evaluate(x, True)
            self.out = self.all(self.eq(evaluate(self.s, True), x),
                                self.neg(self.eq(x, self.s)))
            self.inc = self.all(self.eq(evaluate(self.p, False), x),
                                self.neg(self.eq(x, self.p)))
        self.length = m+len(self.gates)
        assert all(1 <= len(src) <= 2 for _, src in self.gates)

    def add(self, op, args):
        # Optional simplifications depend only on gate IDs and fixed constants.
        if op == "not":
            if args[0] < 2:
                return 1-args[0]
        else:
            x, y = sorted(args)
            if x == y:
                return x
            if x < 2:
                return x if x == int(op == "or") else y
            args = (x, y)
        key = op, tuple(args)
        if key not in self.cache:
            self.cache[key] = super().add(op, args)
        return self.cache[key]

    def fold(self, op, args):
        if not args:
            return int(op == "and")
        w = args[0]
        for a in args[1:]:
            w = self.add(op, (w, a))
        return w

    def all(self, *args):
        return self.fold("and", args)

    def any(self, *args):
        return self.fold("or", args)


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
        # One gate on the claimed predecessors in the supplied array.
        op, src = trace.gates[pos-m]
        w = [tape[j] for j in src]
        return {"and": A, "or": R, "not": N}[op](*w)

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


class Wider(Grid):
    """Use trace states as tile addresses. Header m is the new address length."""
    def prefixes(self, xs):
        bank = {}
        span = 1
        while span <= len(xs):
            for j in range(0, len(xs)-span+1, span):
                bank[j, span] = self.all(*xs[j:j+span])
            span *= 2
        out = []
        for j in range(len(xs)):
            terms = []
            while j:
                step = j & -j
                j -= step
                terms.append(bank[j, step])
            out.append(self.all(*terms))
        return out

    def lt(self, x, y):
        equal = [self.same(u, v) for u, v in zip(x, y)]
        high = self.prefixes(equal[::-1])[::-1]
        return self.any(*(self.all(self.neg(u), v, e)
                          for u, v, e in zip(x, y, high)))

    def subtract(self, x, c):
        flags, equal = bits(c, len(x)), self.literals(x, c)
        choices = [[] for _ in x]
        for i, f in enumerate(flags):
            if f:
                for j, e in enumerate(self.prefixes(equal[i+1:]), i+1):
                    choices[j].append(self.all(self.neg(x[i]), e))
        return [same if f else self.neg(same) for f, same in zip(flags, [
            self.same(b, self.any(*borrow)) for b, borrow in zip(x, choices)])]

    def __init__(self, original, toy=False):
        self.trace = h = Trace(original, toy)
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
