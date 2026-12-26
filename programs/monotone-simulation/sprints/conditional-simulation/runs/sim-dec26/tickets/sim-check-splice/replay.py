"""Independent replay for sim-check-splice. Run with Python 3, assertions enabled.

A wire is an integer packing a truth table. Only Gate methods build circuit gates.
Control flow in the construction uses fixed indices, never the value of a wire.
"""
from itertools import product


class Gate:
    def __init__(self, bits):
        self.rows = 1 << bits
        self.one = (1 << self.rows) - 1
        self.binary = 0
        self.transcript = []

    def inputs(self, bits):
        for j in range(bits):
            width = 1 << j
            yield (self.one // ((1 << width) + 1)) << width

    def meet(self, x, y):
        self.binary += 1
        return x & y

    def join(self, x, y):
        self.binary += 1
        return x | y

    def vote(self, x, y, z):
        return self.join(self.meet(x, y), self.meet(self.join(x, y), z))

    def invert(self, x):
        self.transcript.append(x)
        return self.one ^ x


def source(g, X, ops):
    """Yield each NOT input, accept its replacement, finally yield the answer.

    ops=None exposes arbitrary transcripts and output. Otherwise each NOT after
    the first depends on its predecessor. The first replacement has fan-out.
    """
    first = None
    p = X[0]
    for j, x in enumerate(X[1:]):
        z = yield p
        if j == 0:
            first = z
        if ops is None:
            p = x
        else:
            p = (g.join if ops[j] else g.meet)(x, z)
    if ops:
        p = g.join(p, g.meet(first, X[-1]))
    yield p


def native(x, q, ops):
    """Direct scalar ground truth for one source input."""
    p, h = x & 1, 0
    for j in range(q):
        h = 2*h + p
        v = (x >> (j+1)) & 1
        if ops is None:
            p = v
        else:
            p = max(v, 1-p) if ops[j] else min(v, 1-p)
    if ops:
        p = max(p, min(1-(x & 1), (x >> q) & 1))
    return h, p


def pass_once(g, X, ops, U, W):
    """W is low bit first. Recursion makes the small rows before unwinding."""
    q = len(X) - 1
    gates = g.binary
    stream = source(g, X, ops)
    incoming = next(stream)
    price = q + 2 if ops else 0  # binary gates in the source
    envelope = 0

    def column(j, unary):
        nonlocal incoming, envelope
        N = len(unary) - 1
        if j == len(W):
            return [0] + [g.one] * (N+1)
        w = W[j]
        upper = (N + 1) // 2
        envelope += 2*upper + 3*(N+2) + 5*(N+1)
        ext = unary + [0, 0]

        def carry(i, unit):
            a = 2*i - unit
            return g.join(ext[a], g.meet(w, ext[a-1]))

        up = [g.one] + [carry(i, 0) for i in range(1, upper+1)]
        D = column(j+1, up)
        p = 0
        if j < q:
            # A second quotient, with the unit included before division.
            z = D[0]
            for i in range(1, upper+2):
                z = g.join(z, g.meet(carry(i, 1), D[i]))
            p = incoming
            incoming = stream.send(z)
        small = g.meet(w, p)
        large = g.join(w, p)
        return [g.join(D[k//2], g.meet(large if k % 2 else small, D[k//2+1]))
                for k in range(N+2)]

    D = column(0, U)
    assert g.binary - gates <= price + envelope
    assert envelope <= 18*(len(U)-1) + 21*len(W)
    return D, incoming


def finish(g, U, D, f, pairs, e):
    y = 0
    for i, (a, b) in enumerate(pairs):
        tie = g.join(e, g.vote(a, b, f))
        y = g.join(y, g.meet(U[i], g.join(D[i], g.meet(D[i+1], tie))))
    return y


def read(g, X, ops, U):
    """The final call stops just before the terminal, so D can drive routing."""
    q, K = len(X)-1, len(U)
    d = (K + (1 << q) - 2).bit_length()
    word = []
    for j in reversed(range(d)):
        D, f = pass_once(g, X, ops, U, [g.one]*j + [0] + word)
        v = finish(g, U, D, f, [(0, 0)]*K, g.one)
        word.insert(0, g.invert(v))
    return pass_once(g, X, ops, U, word)


def expected(g, X, ops, r):
    q = len(X)-1
    by_rank = {}
    answer = 0
    for x in range(1 << len(X)):
        h, f = native(x, q, ops)
        at = g.one
        for i, mask in enumerate(X):
            at &= mask if x >> i & 1 else g.one ^ mask
        by_rank[r+h] = by_rank.get(r+h, 0) | at
        if f:
            answer |= at
    return by_rank, answer


def all_addresses(q, K, ops):
    bits = q+1 + 2*K
    g = Gate(bits)
    it = g.inputs(bits)
    X = [next(it) for _ in range(q+1)]
    pairs = [(next(it), next(it)) for _ in range(K)]
    d = (K + (1 << q) - 2).bit_length()
    S = q + (q + 2 if ops else 0)
    cap = S + 40*(K+d)
    for r, (a, b) in enumerate(pairs):
        U = [g.one if i <= r else 0 for i in range(K)]
        groups, f = expected(g, X, ops, r)
        F = (a & b) | (a & f) | (b & f)
        gt = 0
        for ell in reversed(range(1 << d)):
            eq = groups.get(ell, 0)
            W = [0 if ell >> j & 1 else g.one for j in range(d)]
            start = g.binary
            D, out = pass_once(g, X, ops, U, W)
            assert D[r] == gt and D[r+1] == gt | eq and eq & (out ^ f) == 0
            core = g.binary - start
            for e in (0, g.one):
                before = g.binary
                y = finish(g, U, D, out, pairs, e)
                assert y == gt | (eq & (e | F))
                assert g.binary - before == 9*K and core + 9*K <= cap
            gt |= eq
        assert gt == g.one and not g.transcript
        before = g.binary
        D, out = read(g, X, ops, U)
        assert out == f and D == [g.one ^ x for x in U] + [g.one]
        assert finish(g, U, D, out, pairs, 0) == F
        assert g.binary - before + d <= (d+1)*cap + d
        assert len(g.transcript) == d
        for j, bit in enumerate(reversed(g.transcript)):
            assert bit == sum(mask for s, mask in groups.items() if s >> j & 1)
        g.transcript.clear()
    return K * g.rows * (2 << d), K * g.rows

def forward(g, inputs):
    """Record old input wires in descending bitonic sort."""
    width = 1 << (len(inputs)-1).bit_length() if inputs else 0
    w = inputs + [0] * (width-len(inputs))
    log = []
    size = 2
    while size <= width:
        step = size // 2
        while step:
            for u in range(width):
                v = u ^ step
                if u < v:
                    i, j = (v, u) if u & size else (u, v)
                    a, b = w[i], w[j]
                    log.append((i, j, a, b))
                    w[i], w[j] = g.join(a, b), g.meet(a, b)
            step //= 2
        size *= 2
    assert w[len(inputs):] == [0] * (width-len(inputs))
    return [g.one] + w[:len(inputs)], log, width


def merge(j, u, q):
    """Above the seed tables, vary all ranks and all seed answers independently."""
    B = 2*((1 << j)-1)
    bits = B*(u+1) + q+1
    g = Gate(bits)
    it = g.inputs(bits)
    X = [next(it) for _ in range(q+1)]
    ops = [i % 2 for i in range(q)]
    raw, even, odd = [], [], []
    for _ in range(B):
        a = next(it)
        raw.append(a)
        # Supply a unary rank by counting an independent block of u bits.
        row = [g.one] + [0]*u
        for _ in range(u):
            x = next(it)
            row = [g.one] + [row[k] | (x & row[k-1]) for k in range(1, u+1)]
        even.extend(row[1:])
        odd.append([(a & s) | t for s, t in zip(row, row[1:] + [0])])

    U, log, width = forward(g, even)
    K, d = B*u+1, (B*u + (1 << q) - 1).bit_length()
    assert len(U) == K and g.binary == 2*len(log)
    # Independent threshold recurrence on the input list checks every sorted cut.
    thresholds = [g.one] + [0]*len(even)
    for x in even:
        for i in reversed(range(1, K)):
            thresholds[i] |= x & thresholds[i-1]
    assert thresholds == U
    D, out = read(g, X, ops, U)
    assert len(g.transcript) == d
    assert D == [x ^ g.one for x in U] + [g.one]
    work = D[1:K] + [g.one] * (width - len(even))
    for i, k, a, b in reversed(log):
        hi, lo = work[i], work[k]
        work[i], work[k] = g.join(hi, g.meet(b, lo)), g.join(hi, g.meet(a, lo))
    assert work[:len(even)] == [x ^ g.one for x in even]
    leaves = []
    for i, tests in enumerate(odd):
        y = 0
        for mask, test in zip(work[i*u:(i+1)*u] + [g.one], tests):
            y = g.join(y, g.meet(mask, test))
        leaves.append(y)
    assert leaves == raw

    def tree(xs):
        if len(xs) == 1:
            return xs[0]
        mid = len(xs)//2
        return g.vote(tree(xs[:mid]), tree(xs[mid:-1]), xs[-1])

    left, right = tree(leaves[:B//2]), tree(leaves[B//2:])
    result = finish(g, U, D, out, [(left, right)]*K, 0)
    groups, true = expected(g, X, ops, 0)
    assert out == true
    assert result == ((left & right) | (right & true) | (left & true))
    for h, mask in groups.items():
        for r in range(K):
            at = mask & U[r] & D[r+1]
            for k, v in enumerate(reversed(g.transcript)):
                assert at & v == (at if (h+r) >> k & 1 else 0)
    S = 2*q+2 if q else 0
    other = 6*len(log) + 2*B*(u+1) + 4*((B-2)//2)
    assert g.binary <= (d+1)*(S+40*(K+d)) + other and len(g.transcript) == d
    return g.rows


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    circuits = queries = reads = 0
    for q in range(5):
        for ops in [None, *product((0, 1), repeat=q)]:
            for K in range(1, 6):
                a, b = all_addresses(q, K, ops)
                circuits += 1
                queries += a
                reads += b
    print("parameter sets, addressed rows, readouts", circuits, queries, reads)
    joins = [(j, u, q) for j, last in ((1, 5), (2, 2), (3, 0))
             for u in range(last+1) for q in (0, 3)]
    print("tree cases, rows", len(joins), sum(merge(*case) for case in joins))


if __name__ == "__main__":
    main()
