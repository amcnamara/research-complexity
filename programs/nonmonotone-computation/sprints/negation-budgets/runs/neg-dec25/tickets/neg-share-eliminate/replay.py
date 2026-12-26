"""Finite controls for one-NOT elimination. Python 3, standard library only."""
from functools import lru_cache
from itertools import permutations, product
from math import comb


class Positive:
    """Wire numbers below n are inputs, then zero, one and binary gates."""

    def __init__(self, n):
        self.n = n
        self.zero, self.one = n, n+1
        self.ops = []

    def op(self, is_and, a, b):
        wire = self.n+2+len(self.ops)
        assert 0 <= a < wire and 0 <= b < wire
        self.ops.append((is_and, a, b))
        return wire

    def both(self, a, b):
        return self.op(True, a, b)

    def either(self, a, b):
        return self.op(False, a, b)

    def every(self, wires):
        out = self.one
        for w in wires:
            out = self.both(out, w)
        return out

    def some(self, wires):
        out = self.zero
        for w in wires:
            out = self.either(out, w)
        return out

    def threshold(self, wires, k):
        dp = [self.one]+[self.zero]*k
        for w in wires:
            for j in range(k, 0, -1):
                dp[j] = self.either(dp[j], self.both(dp[j-1], w))
        return dp[k]

    def evaluate(self, inputs, mask):
        assert len(inputs) == self.n
        v = inputs+[0, mask]
        for is_and, a, b in self.ops:
            v.append(v[a] & v[b] if is_and else v[a] | v[b])
        return v

    def copy(self, other, out, inputs, dual=False):
        assert len(inputs) == other.n
        wires = inputs+([self.one, self.zero] if dual else [self.zero, self.one])
        for is_and, a, b in other.ops:
            wires.append(self.op(is_and != dual, wires[a], wires[b]))
        return wires[out]


def packed(n, rows):
    buf = [bytearray((len(rows)+7)//8) for _ in range(n)]
    for i, row in enumerate(rows):
        for j in range(n):
            if row >> j & 1:
                buf[j][i//8] |= 1 << (i % 8)
    return [int.from_bytes(col, 'little') for col in buf], (1 << len(rows))-1


def deletion_gate_test(n, k, make_branches, d, rows):
    x = list(range(n))
    a, b, g, c = (Positive(n) for _ in range(4))
    low = make_branches(b, x, False)
    high = make_branches(a, x, True)
    switch = g.threshold(x, k)

    @lru_cache(None)
    def prune(depth, erased):
        root = c.copy(b, low, [c.zero if erased >> i & 1 else i for i in x])
        if depth == 0:
            return root
        sub = [prune(depth-1, erased | (1 << i)) for i in x]
        return c.both(root, c.copy(g, switch, sub, dual=True))

    floor = c.copy(a, high, x)
    answers = [c.either(floor, prune(j, 0)) for j in range(d+1)]
    inputs, mask = packed(n, rows)
    hi = a.evaluate(inputs, mask)[high]
    lo = b.evaluate(inputs, mask)[low]
    guard = g.evaluate(inputs, mask)[switch]
    assert not hi & ~lo
    desired = hi | (lo & ~guard)
    v = c.evaluate(inputs, mask)
    errors = [(v[out] ^ desired).bit_count() for out in answers]
    assert errors[-1] == 0 and errors[-2] > 0
    assert not any(desired & ~v[out] for out in answers)
    print('deletion inputs, rows, cumulative gates, errors by depth', n, len(rows),
          len(c.ops), errors)


def core_test(d):
    def arms(c, x, upper):
        if upper:
            return c.both(x[-1], c.threshold(x, d))
        return c.either(x[-1], c.both(c.every(x[:d-1]), c.some(x[d-1:-1])))
    deletion_gate_test(2*d, d, arms, d, range(1 << (2*d)))


def group_test():
    # Three groups of lengths three and six. Two extra bits.
    sizes = [3, 6]*3+[2]
    n = sum(sizes)

    def arms(c, x, upper):
        full, conflict = [], []
        for j in range(0, 27, 9):
            a, b = x[j:j+3], x[j+3:j+9]
            full.append(c.either(c.every(a), c.every(b)))
            conflict.append(c.both(c.some(a), c.some(b)))
        enabled = c.both(c.every(full), c.some(x[-2:]))
        return c.both(enabled, c.some(conflict)) if upper else enabled

    # One representative for every tuple of within-arm Hamming weights.
    rows = []
    for weights in product(*(range(size+1) for size in sizes)):
        row, base = 0, 0
        for w, size in zip(weights, sizes, strict=True):
            row |= ((1 << w)-1) << base
            base += size
        rows.append(row)
    deletion_gate_test(n, 15, arms, 1, rows)


def cubes():
    """Direct truth-table test and independent minimax depth calculation."""
    n = 3
    words = range(1 << n)
    subsets = [[y for y in words if y & x == y] for x in words]

    def increasing(t):
        return all(t[y] <= t[x] for x in words for y in subsets[x])

    tests = [t for t in product(range(2), repeat=len(words)) if increasing(t)]
    assert len(tests) == 20
    checked = 0
    for a, b, g in product(tests, repeat=3):
        if any(a[x] > b[x] for x in words):
            continue
        f = tuple(a[x] if g[x] else b[x] for x in words)
        if not increasing(f):
            continue
        checked += 1
        minimal = [z for z in words if b[z] and all(not b[y] for y in subsets[z] if y != z)]
        depth = {}
        for x in words:
            if f[x]:
                continue
            if not b[x]:
                depth[x] = 0
                continue
            depth[x] = 1 + min(max((depth[x ^ (1 << i)] for i in range(n)
                                      if p >> i & 1), default=0) for p in subsets[x] if g[p])
            assert depth[x] <= sum(z in subsets[x] for z in minimal)
        trial = b
        for d in range(n+1):
            for x in words:
                if f[x]:
                    assert a[x] or trial[x]
                else:
                    assert bool(trial[x]) == (d < depth[x])
            trial = tuple(b[x] and not g[sum((1-trial[x & ~(1 << i)]) << i
                                               for i in range(n))] for x in words)
    print('increasing triples with A<=B and increasing output on three bits', checked)


def priced(c, base, output, prepaid, k):
    """All budgets up to k-1-|T|. Never unfold the proof tree."""
    width = k-prepaid.bit_count()
    assert width > 0
    wires = [[i if j or prepaid >> i & 1 else c.zero for j in range(width)]
             for i in range(base.n)]
    wires.extend([[c.zero]*width, [c.one]*width])
    for is_and, a, b in base.ops:
        if is_and:
            wires.append([c.some(c.both(wires[a][t], wires[b][j-t]) for t in range(j+1))
                          for j in range(width)])
        else:
            wires.append([c.either(wires[a][j], wires[b][j]) for j in range(width)])
    return wires[output][-1]


def board_test():
    # d=1, one extra mandatory bit. Six independent prepaid sets are necessary.
    n, k = 10, 5
    b, c = Positive(n), Positive(n)
    row = [list(range(i, i+3)) for i in (0, 3, 6)]
    col = list(zip(*row))
    low = b.every([9]+[b.some(line) for line in row+col])
    some_pair = c.some(c.both(i, 3+j) for i in range(3) for j in range(3) if i != j)
    base = c.copy(b, low, list(range(n)))
    direct = c.both(base, some_pair)
    high = c.both(c.threshold(range(n), k), direct)
    perms = [sum(1 << (3*i+p[i]) for i in range(3)) for p in permutations(range(3))]
    probes = [priced(c, b, low, mask, k) for mask in perms]
    rebuilt = c.either(high, c.some(probes))
    inputs, universe = packed(n, range(1 << n))
    v = c.evaluate(inputs, universe)
    assert v[rebuilt] == v[direct]
    assert all((v[base] >> x & 1) == (v[direct] >> x & 1) for x in range(1 << n)
               if x.bit_count() < k)
    assert all(sum(v[t] >> (p | 512) & 1 for t in probes) == 1 for p in perms)
    assert all(v[t] >> (p | 512) & 1 for p, t in zip(perms, probes, strict=True))
    print('board inputs, price sets, gates including direct check', 1 << n,
          len(probes), len(c.ops))


def shared_gate_test():
    n, k = 7, 5
    b, c = Positive(n), Positive(n)
    dup = 0
    for _ in range(18):
        dup = b.both(dup, dup)
    term = b.both(dup, b.threshold(range(1, n), 2))
    plain = priced(c, b, term, 0, k)
    paid = priced(c, b, term, 1, k)
    inputs, universe = packed(n, range(1 << n))
    v = c.evaluate(inputs, universe)
    assert v[plain] == 0 and v[paid] == b.evaluate(inputs, universe)[term]
    print('repeated label, multiplicity, gates for both prices', 0, 1 << 18, len(c.ops))


def masks(l):
    n = 4*l
    all_bits = (1 << n)-1
    yes = [x for x in range(all_bits+1) if x.bit_count() == l and x & 1]
    no = [x for x in range(all_bits+1) if x.bit_count() == 3*l and not x & 1]
    # Independent endpoint counts for each single call.
    def value(x):
        g = x.bit_count() >= 2*l
        f = x.bit_count() > 3*l or bool(x & 1 and x.bit_count() >= l)
        return (g and f, g or f, g)

    table = [value(x) for x in range(all_bits+1)]
    best = [0, 0]
    for mask in range(all_bits+1):
        for insert in (0, 1):
            def reads(x):
                return table[x | mask if insert else x & mask]
            p = list(zip(*(reads(x) for x in yes)))
            q = list(zip(*(reads(x) for x in no)))
            drops = [sum(a)*(len(no)-sum(b)) for a, b in zip(p, q, strict=True)]
            assert drops[2] == drops[1 if insert else 0] == 0
            best[insert] = max(best[insert], *drops)
    total = len(yes)*len(no)
    assert max(best)*4**(l-1) <= total*3**(l-1)
    assert 4**(l-1)*comb(3*l, l) <= 3**(l-1)*comb(4*l-1, l)
    print('mask length, endpoint pairs, most drops for deletion and insertion', n, total, best)


if __name__ == '__main__':
    cubes()
    core_test(4)
    group_test()
    board_test()
    shared_gate_test()
    for level in (2, 3):
        masks(level)
