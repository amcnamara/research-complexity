"""Finite support version of transfer.md. No dependencies. Use cases.py for tests."""

from itertools import product


class Positive:
    """Wires 0,1 are constants, then n inputs, then binary gates in order."""

    def __init__(self, n):
        self.n = n
        self.gates = {}

    def add(self, op, a, b):
        v = self.n + 2 + len(self.gates)
        assert 0 <= a < v and 0 <= b < v and op in ('&', '|')
        self.gates[v] = (op, a, b)
        return v

    def fold(self, op, wires):
        it = iter(wires)
        a = next(it, int(op == '&'))
        for b in it:
            a = self.add(op, a, b)
        return a

    def evaluate(self, inputs, ones):
        """Pack arbitrarily many assignments as bits of the input integers."""
        assert len(inputs) == self.n
        values = [0, ones] + list(inputs)
        for v, (op, a, b) in self.gates.items():
            assert v == len(values)
            x, y = values[a], values[b]
            values.append((x & y) if op == '&' else (x | y))
        return values


def combine(a, b):
    return {x | y for x in a for y in b}


def supports(source, root):
    """Collect actual inside and outside supports, aggregating every occurrence."""
    proofs = {0: set(), 1: {0}}
    for i in range(source.n):
        proofs[2 + i] = {1 << i}
    for v, (op, a, b) in source.gates.items():
        x, y = proofs[a], proofs[b]
        proofs[v] = combine(x, y) if op == '&' else x | y
    outside = {v: set() for v in proofs}
    outside[root].add(0)
    for v in reversed(source.gates):
        op, a, b = source.gates[v]
        for i, j in ((a, b), (b, a)):
            extension = combine(outside[v], proofs[j]) if op == '&' else outside[v]
            outside[i].update(extension)
    return proofs, outside


def prime_reps(matrix):
    """Return one actual representative of each nonempty prime generator."""
    reps = {v: k for k, v in matrix.items() if v}
    primes = []
    for row in sorted(reps, key=len):
        covered = set()
        for prime in primes:
            if prime < row:
                covered.update(prime)
        if row != covered:
            primes.append(row)
    return [reps[p] for p in primes]


class GridFailure(ValueError):
    """Missing entries of the prime product cover."""


class Table:
    def __init__(self, inside, outside, keep, columns):
        self.columns = columns
        self.rows = {
            p: frozenset(c for c in outside if keep(c | p)) for p in inside
        }
        self.cols = {
            c: frozenset(p for p in inside if c in self.rows[p]) for c in outside
        }
        self.r = prime_reps(self.rows)
        self.c = prime_reps(self.cols)
        self.keys = self.c if columns else self.r
        self.bits = {}

    def read(self, circuit, context):
        if self.columns:
            wanted = self.cols[context]
            return circuit.fold('|', (self.bits[c] for c in self.c
                                      if self.cols[c] <= wanted))
        return circuit.fold('|', (self.bits[p] for p in self.r
                                  if context in self.rows[p]))


def grid(left, right, d, keep):
    goal = {(p, q) for p, q in product(left.rows, right.rows) if keep(d | p | q)}
    found, terms = set(), []
    for i, j in product(left.c, right.c):
        box = set(product(left.cols[i], right.cols[j]))
        if box <= goal:
            found |= box
            terms.append((i, j))
    if found != goal:
        raise GridFailure(len(goal - found))
    return terms


def compile_proofs(source, root, keep, columns, repair=None):
    """Construct the binary DAG for J. Optional callback repairs failed grids."""
    P, C = supports(source, root)
    out = Positive(source.n)
    T = {}
    extra = 0
    for v in P:
        t = T[v] = Table(P[v], C[v], keep, v in columns)
        if v not in source.gates:
            t.bits = dict.fromkeys(t.keys, v)
            continue
        op, a, b = source.gates[v]
        l, r = T[a], T[b]
        if not t.columns:
            assert not l.columns and not r.columns
            if op == '|':
                lifted = list(l.bits.items()) + list(r.bits.items())
            else:
                lifted = [(p | q, out.add('&', l.bits[p], r.bits[q]))
                          for p, q in product(l.r, r.r)]
            for k in t.r:
                t.bits[k] = out.fold('|', (bit for p, bit in lifted
                                           if t.rows[k] <= t.rows[p]))
        elif op == '|':
            for d in t.c:
                t.bits[d] = out.add('|', l.read(out, d), r.read(out, d))
        elif l.columns and r.columns:
            pairs = {(i, j): out.add('&', l.bits[i], r.bits[j])
                     for i, j in product(l.c, r.c)}
            for d in t.c:
                try:
                    boxes = grid(l, r, d, keep)
                except GridFailure as error:
                    if repair is None:
                        raise
                    start = len(out.gates)
                    t.bits[d] = repair(out, v, d, l, r, error.args[0])
                    extra += len(out.gates) - start
                else:
                    t.bits[d] = out.fold('|', (pairs[k] for k in boxes))
        else:
            if l.columns:
                l, r = r, l
            for d in t.c:
                t.bits[d] = out.fold('|', (out.add('&', l.bits[p], r.read(out, d | p))
                                           for p in l.r))
    result = T[root].read(out, 0)
    w = max(1, max(len(t.bits) for t in T.values()))
    assert len(out.gates) <= len(source.gates) * (w*w + w**3) + extra
    return out, result, T, w
