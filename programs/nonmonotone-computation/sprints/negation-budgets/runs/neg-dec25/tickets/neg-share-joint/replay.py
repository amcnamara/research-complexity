"""Finite controls for one common positive-coin DAG. Python standard library.

A wire value in the gate replays is a packed truth table on all data.
The tape index runs outside the data loop. No optimization of gate counts.
"""
from itertools import product


class Circuit:
    def __init__(self, n):
        self.x = list(range(2, 2+n))
        self.rows = []
        self.out = []

    def gate(self, op, a, b=0):
        j = 2+len(self.x)+len(self.rows)
        assert 0 <= a < j and 0 <= b < j
        self.rows.append((op, a, b))
        return j

    def either(self, a, b):
        return self.gate("|", a, b)

    def both(self, a, b):
        return self.gate("&", a, b)

    def neg(self, a):
        return self.gate("!", a)

    def any(self, signals):
        w = 0
        for v in signals:
            w = self.either(w, v)
        return w

    def all(self, signals):
        w = 1
        for v in signals:
            w = self.both(w, v)
        return w

    def uses(self):
        return sum(op == "!" for op, _, _ in self.rows)

    def run(self, inputs, mask):
        assert len(inputs) == len(self.x)
        signals = [0, mask, *inputs]
        for op, a, b in self.rows:
            if op == "|":
                w = signals[a] | signals[b]
            elif op == "&":
                w = signals[a] & signals[b]
            else:
                assert op == "!"
                w = mask ^ signals[a]
            signals.append(w)
        return signals

    def counts(self, wires):
        cuts = [1]
        for x in wires:
            cuts = [1]+[self.either(p, self.both(x, u))
                        for p, u in zip(cuts[1:]+[0], cuts)]
        return cuts

    def ge(self, bits, bound):
        if bound < 0:
            return 1
        if bound >= 1 << len(bits):
            return 0
        w = 1
        for i, x in enumerate(bits):
            op = self.both if bound >> i & 1 else self.either
            w = op(x, w)
        return w

    def leaves(self, cuts):
        # One comparison and one NOT per depth, shared across all leaves.
        assert cuts[0] == 1 and len(cuts).bit_count() == 1
        active = {0: 1}
        step = len(cuts)//2
        while step:
            right = self.any(self.both(cuts[j+step], flag) for j, flag in active.items())
            left = self.neg(right)
            active = {j+i: self.both(branch, flag) for j, flag in active.items()
                      for i, branch in [(0, left), (step, right)]}
            step //= 2
        return [active[i] for i in range(len(cuts))]


def source(q, residue, private):
    """One of three rows. Use the guard count itself as input in the second mode."""
    b = (1 << q)-1
    t = 3*b
    if private:
        assert q == 1
        g = Circuit(4*t)
        upper, lower, guards = [], [], []
        for i in range(t):
            a, x, y, z = g.x[4*i:4*i+4]
            threshold = g.counts([a, x, y, z])[2]
            guards.append(threshold)
            upper.append(g.either(a, threshold))
            lower.append(g.either(g.both(a, threshold), g.both(x, y)))
        force = g.any(lower)
        enable = g.all(upper)
        cuts = g.counts(guards)
    else:
        g = Circuit(t.bit_length())
        force, enable = 0, 1
        cuts = [1]+[g.ge(g.x, j) for j in range(1, t+1)]
    color = [(j % 2) ^ (j % 3 == residue) for j in range(t+1)]
    change = [0]+[j for j in range(1, t+1) if color[j] != color[j-1]]
    assert len(change) == b+1
    flags = g.leaves([cuts[j] for j in change])
    for bit in (0, 1):
        answer = g.any(flag for flag, j in zip(flags, change) if color[j] == bit)
        g.out.append(g.either(force, g.both(enable, answer)))
    assert g.uses() == q
    return g


def expected(x, t, private):
    if private:
        words = [(x >> (4*i)) & 15 for i in range(t)]
        # Independent of the gate implementations of P and C.
        guards = [w.bit_count() >= 2 for w in words]
        h = [bool(w & 1 or w & 6 == 6) for w in words]
        if any(a and b for a, b in zip(guards, h)):
            return (1, 1)
        if not all(a or b for a, b in zip(guards, h)):
            return (0, 0)
        j = sum(guards)
    else:
        j = min(t, x)
    return (1-j%2, j%2)


def frozen(g, src, xs, q):
    """All rank cuts and two lists of odd cuts, sharing each frozen copy."""
    even, odd = [], [[], []]
    for j in range(1 << q):
        wanted = [j >> i & 1 for i in reversed(range(q))]
        rank = [0]*(q-src.uses())
        copy = [0, 1, *xs]
        for op, a, c in src.rows:
            if op == "!":
                copy.append(1-wanted[len(rank)])
                rank.append(copy[a])
            else:
                copy.append(g.gate(op, copy[a], copy[c]))
        for table, start in zip([even]+odd, [1]+[copy[y] for y in src.out]):
            w = start
            for x, bit in zip(rank[::-1], wanted[::-1]):
                w = (g.both if bit else g.either)(x, w)
            table.append(w)
    return even, odd


def compile_joint(sources, q, exact):
    """Empirical list through (7), then exact bisection or (8) and (9)."""
    b = (1 << q)-1
    t = 3*b
    n = len(sources[0].x)
    h = 0 if exact else (3*(t+1)-1).bit_length()
    g = Circuit(n+h)
    xs, tape = g.x[:n], g.x[n:]
    data = [frozen(g, src, xs, q) for src in sources]
    m = len(sources)
    w = m*b//(t+1)+1
    e = (m-w)//2
    ranks = g.counts([k for even, _ in data for k in even[1:]])
    vote = [g.counts([k for _, odd in data for k in odd[i]]) for i in range(2)]
    rank = [ranks[j*w] if j*w < len(ranks) else 0 for j in range(t+2)]
    thresholds = []
    for col in vote:
        d = []
        for j in range(t+1):
            k = (j+1)*w+e
            test = col[k] if k < len(col) else 0
            d.append(g.either(rank[j+1], g.both(rank[j], test)))
        thresholds.append(d)
    H = 1 << h
    L = (2*H+2)//3
    if exact:
        assert q == 1
        flags = g.leaves([1]+rank[1:-1])
        for d in thresholds:
            g.out.append(g.any(g.both(y, f) for y, f in zip(d, flags)))
    else:
        phases = [[g.ge(tape, l*H-(j+1)*L) for j in range(t+1)]
                  for l in range(1, 2*b+2)]
        r = [1]+[g.any(g.both(p, v) for p, v in zip(row, rank)) for row in phases]
        flags = g.leaves(r)
        for d in thresholds:
            column = [g.any(g.both(p, y) for p, y in zip(row, d)) for row in phases]
            g.out.append(g.any(g.both(y, f) for y, f in zip(column, flags[1:])))
    assert g.uses() == q+1
    return g, h, rank[:-1], thresholds, flags


def pack(values):
    return sum(int(bit) << i for i, bit in enumerate(values))


def run(q, private, exact, copies):
    t = 3*((1 << q)-1)
    rows = [source(q, a, private) for a in range(3)]
    n = len(rows[0].x)
    size = 1 << n
    full = (1 << size)-1
    inputs = [pack((x >> j) & 1 for x in range(size)) for j in range(n)]
    words = [expected(x, t, private) for x in range(size)]
    targets = [pack(col) for col in zip(*words)]
    if private:
        assert set(words) == set(product((0, 1), repeat=2))
        for x, ans in enumerate(words):
            for i in range(n):
                assert all(a <= b for a, b in zip(ans, words[x | 1 << i]))

    errors = []
    for src in rows:
        value = src.run(inputs, full)
        errors.append((value[src.out[0]] ^ targets[0]) | (value[src.out[1]] ^ targets[1]))
    assert not any(errors[i] & errors[j] for i in range(3) for j in range(i))
    if private:
        # All private repairs (10) in packed form. Check no new joint error.
        for x, label in enumerate(words):
            up, down = full, full
            for j, v in enumerate(inputs):
                if x >> j & 1:
                    up &= v
                else:
                    down &= full ^ v
            for i, bit in enumerate(label):
                assert not (up & ~targets[i] if bit else down & targets[i])
            assert (up & down) == 1 << x

    dag, h, rank, cuts, flags = compile_joint(rows*copies, q, exact)
    H = 1 << h
    L = (2*H+2)//3
    joint = [0]*size
    jumps = [0]*size
    for z in range(H):
        actual = dag.run(inputs + [full*(z >> i & 1) for i in range(h)], full)
        assert sum(actual[f].bit_count() for f in flags) == size
        bad = (actual[dag.out[0]] ^ targets[0]) | (actual[dag.out[1]] ^ targets[1])
        for x in range(size):
            v = sum(actual[y] >> x & 1 for y in rank)-1
            assert 0 <= v <= t
            for i in (0, 1):
                assert (actual[cuts[i][v]] >> x & 1) == words[x][i]
            l = v if exact else ((v+1)*L+z)//H
            assert actual[flags[l]] >> x & 1
            jump = exact or (v*L+z)//H < l
            success = not (bad >> x & 1)
            assert not jump or success
            joint[x] += success
            jumps[x] += jump
    assert set(jumps) == {H if exact else L}
    assert 3*min(joint) >= 2*H
    print(q, n, 3*copies, max(len(r.rows) for r in rows),
          len(dag.rows), dag.uses(), min(joint), H, size*H)


def mixed():
    # The actual three external rows on the first mixed interior column.
    trial = [source(1, a, False) for a in range(3)]
    rows = []
    for src in trial:
        v = src.run([1, 0], 1)
        r, = [v[a] for op, a, _ in src.rows if op == "!"]
        rows.append((r, v[src.out[0]], v[src.out[1]]))
    assert rows == [(0, 0, 1), (0, 1, 0), (1, 0, 1)]
    x = {j for j, (r, a, c) in enumerate(rows) if r == a == 0}
    y = {j for j, (r, a, c) in enumerate(rows) if r == c == 0}
    assert len(x) == len(y) == 1 and not x & y
    ordered = [sorted(2*r+pair[i] for r, *pair in rows) for i in range(2)]
    after = [(a%2, c%2) for a, c in zip(*ordered)]
    assert after == [(0, 0), (1, 1), (0, 1)]
    assert sum((a, c) == (0, 1) for r, a, c in rows) == 2
    print("mixed rows (rank, first, second)", rows, "sorted answers", after)


def downsets():
    # Enumerate ideals of each small cube by the implication on cover edges.
    # Check positive correlation and the linear inequality including slack.
    pairs = triples = 0
    for n in range(5):
        H = 1 << n
        edges = [(x, x | 1 << i) for x in range(H) for i in range(n) if not x >> i & 1]
        ideals = [d for d in range(1 << H)
                  if all(not d >> high & 1 or d >> low & 1 for low, high in edges)]
        assert len(ideals) == [2, 3, 6, 20, 168][n]
        for X, Y in product(ideals, repeat=2):
            x, y = X.bit_count(), Y.bit_count()
            assert x*y <= H*(X & Y).bit_count()
            pairs += 1
        if n > 2:
            continue
        full = (1 << H)-1
        for rank_zero, a, c in product(ideals, repeat=3):
            # a and c are zero sets of the frozen answers on rank zero.
            X, Y = rank_zero & a, rank_zero & c
            w = (rank_zero & ~a).bit_count()
            for hi_a, hi_c in product(ideals, repeat=2):
                # Allow both upper answers independently of the lower ones.
                positive_rank = full ^ rank_zero
                first = (rank_zero & ~a) | (positive_rank & ~hi_a)
                second = (rank_zero & ~c) | (positive_rank & ~hi_c)
                ok = (second & ~first).bit_count()
                slack = max(0, 2*H-3*ok)
                assert X.bit_count()+6*w+2*H <= 6*second.bit_count()+4*slack
                triples += 1
    print("ideal pairs and two-slice profiles", pairs, triples)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to check the assertions.")
    mixed()
    downsets()
    print("q n list max_source receiver NOTs min_success H input_tape_pairs")
    run(1, private=True, exact=True, copies=1)
    run(1, private=True, exact=False, copies=1)
    for q in range(1, 5):
        run(q, private=False, exact=False, copies=1)
    run(2, private=False, exact=False, copies=5)
