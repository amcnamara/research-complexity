"""Two fixed binary-local fixtures. Truth bit j uses big-endian argument index j.

The old truth bits carry tags (proposal, row, entry) through the two traces.
Clock references -l are replaced by actual inputs before building the outer trace.
No problem instance is taken as input.
"""

from collections import Counter
from itertools import accumulate, chain

ID, NOT, AND, OR, DIFF, XOR, EQ, IMPL = 2, 1, 8, 14, 4, 6, 9, 11


def bits(x, n):
    return [(x >> j) & 1 for j in reversed(range(n))]


def number(row):
    x = 0
    for bit in row:
        x = 2*x + bit
    return x


def cols(rows):
    return [sum(x << i for i, x in enumerate(col)) for col in zip(*rows)]


def apply(op, args, mask):
    if not args:
        return mask if op else 0
    if len(args) == 1:
        return (0, mask ^ args[0], args[0], mask)[op]
    x, y = args
    value = 0
    if op & 1:
        value |= mask ^ (x | y)
    if op & 2:
        value |= (mask ^ x) & y
    if op & 4:
        value |= x & (mask ^ y)
    if op & 8:
        value |= x & y
    return value


class Circuit:
    def __init__(self, n):
        self.n = n
        self.wires = [None] * n

    def add(self, op, *args, tag=None):
        assert len(args) <= 2 and 0 <= op < 1 << (1 << len(args))
        self.wires.append((op, args, tag))
        return len(self.wires) - 1

    def mux(self, b, x, y):
        return self.add(OR, self.add(AND, b, x), self.add(DIFF, y, b))

    def fold(self, op, xs):
        while len(xs) > 1:
            xs = [self.add(op, a, b) for a, b in zip(xs[::2], xs[1::2])] + (
                [xs[-1]] if len(xs) % 2 else [])
        return xs[0]

    def inputs(self):
        return chain.from_iterable(args for _, args, _ in self.wires[self.n:])

    def values(self, roots, mask=1):
        assert len(roots) == self.n
        row = list(roots)
        for op, args, tag in self.wires[self.n:]:
            if tag is not None and mask == 1 and not any(roots):
                assert not row[args[0]]
            row.append(apply(op, [row[k] for k in args], mask))
        return row

    def buffered(self, groups):
        """Put roots first. Split all demands and reserve disjoint terminal gates."""
        use = Counter(self.inputs())
        use.update(chain.from_iterable(groups))
        assert min(use) >= 0
        h = Circuit(self.n)
        supply = []

        def split(src, size):
            if size <= 2:
                return [src] * size
            half = size // 2
            return split(h.add(ID, src), half) + split(h.add(ID, src), size-half)

        for k, wire in enumerate(self.wires):
            if wire is None:
                v = h.add(ID, k)
            else:
                op, args, tag = wire
                v = h.add(op, *(supply[a].pop() for a in args), tag=tag)
            supply.append(split(v, use[k]))
        h.groups = [[h.add(ID, supply[k].pop()) for k in group] for group in groups]
        assert not any(supply)
        depth = [1] * self.n
        for _, args, _ in h.wires[self.n:]:
            depth.append(1 + max((depth[k] for k in args), default=1))
        order = sorted(range(len(depth)), key=depth.__getitem__)
        rename = {k: i for i, k in enumerate(order)}
        h.wires = [None] * self.n + [
            (op, tuple(rename[k] for k in args), tag)
            for idx in order[self.n:] for op, args, tag in [h.wires[idx]]]
        h.groups = [[rename[k] for k in group] for group in h.groups]
        h.depth = sorted(depth)
        h.d = h.depth[-1]
        h.level = list(accumulate(Counter(depth)[j] for j in range(h.d+1)))
        counts = Counter(h.inputs())
        assert max(counts.values()) <= 2 and all(counts[k] == 1 for k in range(self.n))
        assert all(not counts[k] for k in chain.from_iterable(h.groups))
        return h


def trace(pair):
    m = len(pair[0])
    c = Circuit(m)
    x = list(range(m))
    nz = c.fold(OR, x)

    def table(side, v):
        values = []
        for k, (args, op) in enumerate(pair[side]):
            leaves = [c.add(ID if op >> j & 1 else 0, nz, tag=(side, k, j))
                      for j in range(1 << len(args))]
            for name in reversed(args):
                leaves = [c.mux(v[name], b, a) for a, b in zip(leaves[::2], leaves[1::2])]
            values.extend(leaves)
        return values

    def test(v):
        return c.fold(AND, [c.add(EQ, i, j) for i, j in zip(x, v)])

    s, p = table(0, x), table(1, x)
    o = test(table(1, s))
    i = c.add(AND, nz, test(table(0, p)))
    return c.buffered([s, p, [nz]*m, [o], [i]*m])


def scans(cost):
    vals = [0]
    for v in cost:
        vals.append(max(v, (vals[-1]+1)//2))
    return vals[1:]


def interface(pair, a):
    m, n, J = a.n, len(a.wires), 2*a.d+2
    s, p, nz, (o,), inc = a.groups
    raw = Circuit(2*n)
    c = raw.add
    one, zero = c(1), c(0)
    # Clock arguments are negative formal variables, one use per occurrence.
    clock = [one] + [-j for j in range(1, J+1)] + [zero]

    def eq(t):
        return c(DIFF, clock[t], clock[t+1])

    def forward_root(k, enable):
        z = c(DIFF, enable, nz[k])
        par = c(ID if pair[0][k][1] & 1 else 0, z, tag=(0, k, 0))
        return c(OR, s[k], par)

    def gate(k, offset):
        op, args, tag = a.wires[k]
        return c(op, *(offset+t for t in args), tag=tag)

    ff, gg, bad = [[], []], [[], []], []
    for k, level in enumerate(a.depth):
        left, right = k, n+k
        en_l = c(NOT, clock[J-level+1])
        en_r = clock[level+1]
        bad.extend([c(DIFF, left, en_l), c(DIFF, right, en_r)])
        if k < m:
            in_u = c(DIFF, -1, clock[a.d+2])
            bad.extend([c(AND, c(AND, en_r, in_u),
                          c(XOR, right, forward_root(k, -2))),
                        c(AND, c(AND, en_l, clock[a.d+2]),
                          c(XOR, left, n+p[k]))])
            new_r, new_l = forward_root(k, eq(1)), n+p[k]
        else:
            bad.extend([c(AND, en_l, c(XOR, left, gate(k, 0))),
                        c(AND, en_r, c(XOR, right, gate(k, n)))])
            new_r, new_l = gate(k, n), gate(k, 0)
        ff[0].append(raw.mux(-J, right, c(DIFF, left, eq(J-level))))
        ff[1].append(c(DIFF, raw.mux(eq(level), new_r, right), -J))
        gg[0].append(c(AND, -1, raw.mux(eq(J-level+1), new_l, left)))
        gg[1].append(raw.mux(-1, c(DIFF, right, eq(level+1)), left))
    bad.extend([c(DIFF, c(DIFF, -1, clock[a.d+2]), o),
                c(DIFF, clock[a.d+2], n+inc[0])])
    out, incoming = c(OR, -1, o), [c(OR, -1, t) for t in inc]
    counts = Counter(raw.inputs())
    cost = [counts[-j]+1 for j in range(1, J+1)]
    W = sum(cost)
    cost[0] += W
    cost[-1] += W
    sizes = list(map(max, scans(cost), reversed(scans(cost[::-1]))))
    assert sum(sizes) <= 14*W
    assert all(max(x, y) <= 2*min(x, y) for x, y in zip(sizes, sizes[1:]))
    w = 2*n + sum(sizes)
    h = Circuit(w)
    pos, blocks = 2*n, [[]]
    for size in sizes:
        blocks.append(range(pos, pos+size))
        pos += size
    offset = a.values([0]*m) + [0]*(w-n)
    inputs = [h.add(NOT, k) if bit else k for k, bit in enumerate(offset[:2*n])]
    free = list(map(iter, blocks))
    def substitute(k):
        if k == zero or k == one:
            return h.add(int(k == one))
        return inputs[k] if k >= 0 else next(free[-k])

    for op, args, tag in raw.wires[2*n:]:
        inputs.append(h.add(op, *map(substitute, args), tag=tag))
    tests = [inputs[k] for k in bad]
    f, g = [[h.add(NOT if bit else ID, inputs[k])
             for bit, k in zip(offset, chain(*side))] for side in [ff, gg]]
    serial = 0
    for j in range(1, J+1):
        block = blocks[j]
        if j > 1:
            tests.append(h.add(DIFF, block[0], blocks[j-1][0]))
        for i, k in enumerate(block):
            if i:
                tests.append(h.add(XOR, k, k-1))
            prev = h.add(1) if j == 1 else blocks[j-1][i % len(blocks[j-1])]
            nxt = h.add(0) if j == J else blocks[j+1][i % len(blocks[j+1])]
            f.append(h.add(DIFF, prev, blocks[J][serial % sizes[-1]]))
            g.append(h.add(IMPL, blocks[1][serial % sizes[0]], nxt))
            serial += 1
    assert max(Counter(k for k in h.inputs() if 2*n <= k < w).values()) <= 23
    h.sizes, h.offset, h.J, h.W = sizes, offset, J, W
    h.groups = [list(range(w)), f, g, tests, [inputs[out]], [inputs[k] for k in incoming]]
    assert max(Counter(tag for _, _, tag in h.wires[w:] if tag is not None).values()) <= 10
    return h


def old(pair):
    m = len(pair[0])
    s, p = [[number(apply(op, [x[k] for k in args], 1) for args, op in side)
             for x in [bits(j, m) for j in range(1 << m)]] for side in pair]
    assert p[0] == p[s[0]] == 0 != s[0]
    return [(x, y) for x, y in enumerate(s) if p[y] == x]


class Example:
    def __init__(self, pair, want):
        a = trace(pair)
        h = self.h = interface(pair, a)
        w, m = h.n, a.n
        self.edges = old(pair)
        assert self.edges == want
        traces = [a.values(bits(x, m)) for x in range(1 << m)]
        self.states = []
        self.at = {}

        def state(t, x, j, y, k):
            left = [int(d <= j) & v for v, d in zip(traces[x], a.depth)]
            right = [int(d <= k) & v for v, d in zip(traces[y], a.depth)]
            clock = [int(l <= t) for l, size in enumerate(h.sizes, 1) for _ in range(size)]
            self.at[t, x, y] = len(self.states)
            self.states.append(bytes(i ^ b for i, b in zip(left+right+clock, h.offset)))

        for x in range(1 << m):
            state(0, x, a.d, 0, 0)
            assert number(self.states[-1][:m]) == x
        assert not any(self.states[0])
        self.f, self.g = {}, {}
        for x, y in self.edges:
            path = [x]
            for t in range(1, h.J+1):
                path.append(len(self.states))
                state(t, x, min(a.d, h.J-t), y, min(a.d, t-1))
            path.append(y)
            for u, v in zip(path, path[1:]):
                assert u not in self.f and v not in self.g
                self.f[u], self.g[v] = v, u
        assert len(set(self.states)) == len(self.states)
        assert len(self.f) == (h.J+1)*len(self.edges)
        self.middle = self.at[a.d+1, *self.edges[0]]
        # Corrupt exactly one last-level gate in the left trace of V_D.
        self.arrival = self.f[self.middle]
        assert self.arrival == self.at[a.d+2, *self.edges[0]]
        spare = bytearray(self.states[self.arrival])
        spare[len(a.wires)-1] ^= 1
        self.spare = bytes(spare)
        assert self.spare not in self.states
        self.a = a
        self.check_moves()

    def check_moves(self):
        h = self.h
        _, f, g, failures, (out,), inc = h.groups
        mask = (1 << len(self.states))-1
        values = h.values(cols(self.states), mask)
        assert not any(values[t] for t in failures)
        assert values[out] == sum(1 << i for i in self.f)
        assert all(values[t] == sum(1 << i for i in self.g) for t in inc)
        for move, target in [(f, self.f), (g, self.g)]:
            present = sum(1 << i for i in target)
            result = cols([self.states[target[i]] if i in target else bytes(h.n)
                           for i in range(len(self.states))])
            assert all(values[k] & present == x for k, x in zip(move, result))
        # Exactly one physical flip in every possible place of a middle word.
        root = self.states[self.middle]
        all_flips = (1 << h.n)-1
        corrupt = [(all_flips if v else 0) ^ (1 << k) for k, v in enumerate(root)]
        vals = h.values(corrupt, all_flips)
        failed = 0
        for k in failures:
            failed |= vals[k]
        assert failed == all_flips
        h.values(bytes(h.n))  # Check every tagged input at the shifted source.
        # The forward step erases the corrupt gate and the backward step
        # regenerates the true gate. Both flags are open even on the spare.
        alternate = h.values(self.spare)
        assert alternate[out] and all(alternate[t] for t in inc)
        assert any(alternate[t] for t in failures)
        v = bytes(alternate[t] for t in f)
        assert v == self.states[self.f[self.arrival]]
        returned = h.values(v)
        assert bytes(returned[t] for t in g) == self.states[self.arrival] != self.spare

    def outer(self):
        h = self.h
        # No smaller power can pay even the 2w term.
        r = 1 << (4*h.n-1).bit_length()
        while True:
            inc = h.groups[-1]
            copies = [inc[j % len(inc)] for j in range(1 + 3*r//2)]
            a = h.buffered(h.groups[:-1]+[copies])
            a.r, a.q = r, 2*a.d+3
            if r//2 >= 2*h.n + a.q:
                break
            r *= 2
        a.zero = a.values(bytes(a.n))
        a.K = a.q*(a.q-1)//2 + (a.n+1+len(a.groups[3]))*a.q
        a.M = a.q*len(a.wires)+2*sum(a.level)+a.q*r+r+2*a.K
        return a


def binary(s, p):
    return [[((0, 1), sum(bits(y, 2)[j] << i for i, y in enumerate(values)))
             for j in range(2)] for values in (s, p)]


def fixtures():
    # Every argument in the first pair is name zero, including repeated positions.
    heavy = [[((0, 0), op) for op in side] for side in ((8, 1), (8, 8))]
    yield 'heavy', heavy, [(0, 1), (3, 2)]
    yield 'loop', binary([2, 1, 2, 3], [0, 1, 0, 0]), [(0, 2), (1, 1)]
    yield 'red', binary([2, 0, 1, 3], [0, 2, 0, 3]), [(0, 2), (2, 1), (3, 3)]
    yield 'cycle', binary([1, 1, 3, 2], [0, 0, 3, 2]), [(0, 1), (2, 3), (3, 2)]


def main():
    for name, pair, edges in fixtures():
        ex = Example(pair, edges)
        h = ex.h
        print(name, 'inner width', h.n, 'J', h.J, 'W', h.W, 'clock copies', sum(h.sizes),
              'valid', len(ex.states), 'middle flips', h.n, flush=True)
        if name in ('heavy', 'loop'):
            a = ex.outer()
            print('R', a.r, 'd', a.d, 'Q', a.q, 'K', a.K, 'L', len(a.wires), 'M', a.M)


if __name__ == '__main__':
    main()
