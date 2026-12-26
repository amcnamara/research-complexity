"""Build Boolean gate lists, then test them on the complete coin space.

All negations in a built DAG are explicit. Python tests on data used in
constructing finite examples and reference answers are separate.
"""
from itertools import product
from math import comb


class DAG:
    def __init__(self, n):
        self.x = list(range(2, n+2))
        self.offset = n+2
        self.gates = []
        self.out = None

    def add(self, op, a, b=0):
        idx = self.offset + len(self.gates)
        assert 0 <= a < idx and 0 <= b < idx
        self.gates.append((op, a, b))
        return idx

    def times(self, a, b):
        return self.add("&", a, b)

    def plus(self, a, b):
        return self.add("|", a, b)

    def neg(self, a):
        return self.add("!", a)

    def all(self, wires):
        out = 1
        for w in wires:
            out = self.times(out, w)
        return out

    def any(self, wires):
        out = 0
        for w in wires:
            out = self.plus(out, w)
        return out

    def evaluate(self, values, full=1):
        assert len(values) == len(self.x)
        v = [0, full, *values]
        for op, a, b in self.gates:
            if op == "&":
                v.append(v[a] & v[b])
            elif op == "|":
                v.append(v[a] | v[b])
            else:
                assert op == "!"
                v.append(v[a] ^ full)
        return v

    def counts(self, wires):
        levels = [1]
        for x in wires:
            levels = [1] + [self.plus(a, self.times(x, b))
                            for a, b in zip(levels[1:]+[0], levels)]
        return levels

    def at_least(self, low_first, k):
        # Constant comparison, starting at the least significant end.
        if k >= 1 << len(low_first):
            return 0
        ans = 1
        for j, x in enumerate(low_first):
            gate = self.times if k >> j & 1 else self.plus
            ans = gate(x, ans)
        return ans


def sign_pairs(src, dag, xs, outputs=None):
    """Evaluate both signs of an arbitrary gate list, using positive edges."""
    values = [(0, 1), (1, 0), *xs]
    for op, a, b in src.gates:
        lo, hi = values[a]
        if op == "!":
            values.append((hi, lo))
        else:
            r, s = values[b]
            left, right = (dag.times, dag.plus) if op == "&" else (dag.plus, dag.times)
            values.append((left(lo, r), right(hi, s)))
    if outputs is not None:
        return [values[i] for i in outputs]
    return values[src.out]


def cuts(src, dag, xs):
    """Four frozen copies; NOT inputs are taken from the shared copy."""
    n = sum(op == "!" for op, _, _ in src.gates)
    assert n <= 2
    result = []
    for rank in range(4):
        v = [0, 1, *xs]
        transcript = [0]*(2-n)
        wanted = (rank >> 1, rank & 1)
        for op, a, b in src.gates:
            if op == "!":
                v.append(1-wanted[len(transcript)])
                transcript.append(v[a])
            else:
                v.append(dag.add(op, v[a], v[b]))
        for value in (1, v[src.out]):
            for test, proposed in zip(reversed(transcript), reversed(wanted)):
                value = (dag.times if proposed else dag.plus)(test, value)
            result.append(value)
    return result


def read(dag, pos, q):
    """Exactly q shared inversions on a given ordered score."""
    active = {0: 1}
    for k in reversed(range(q)):
        step = 1 << k
        right = dag.any(dag.times(gate, pos[2*(key+step)])
                        for key, gate in active.items())
        left = dag.neg(right)
        new = {}
        for key, gate in active.items():
            new[key] = dag.times(gate, left)
            new[key+step] = dag.times(gate, right)
        active = new
    return dag.any(dag.times(gate, pos[2*j+1]) for j, gate in active.items())


def integrate(dag, signals, u, b, w):
    a = dag.plus(signals[5], dag.times(signals[1], dag.plus(b, w)))
    g = dag.any([signals[6], dag.times(signals[4], b), dag.times(signals[2], u)])
    c = dag.plus(signals[7], dag.times(signals[3], u))
    dag.out = dag.plus(c, dag.times(a, dag.neg(g)))
    return a, g, c


def paired(src):
    n = len(src.x)
    m = max(n, 4)
    M = 4**m
    h = 2*m+2
    dag = DAG(n+h)
    xs = dag.x[:n]
    z = dag.x[n:n+2*m]
    b, a = dag.x[-2:]
    pairs = list(zip(z[1::2], z[0::2]))
    j = dag.any(dag.times(i, k) for i, k in pairs)
    high = dag.times(a, b)
    big = dag.any([high, dag.times(a, dag.at_least(z, (M+2)//3 - 3**m)), dag.times(b, j)])
    u = dag.plus(high, dag.times(a, dag.at_least(z, (2*M+1)//3)))
    full = dag.all(dag.plus(i, k) for i, k in pairs)
    truth, _ = sign_pairs(src, dag, pairs[:n])
    below = dag.all(dag.plus(x, k) for x, (_, k) in zip(xs, pairs))
    w = dag.all([b, full, truth, below])
    sig = cuts(src, dag, xs)
    triple = integrate(dag, sig, u, big, w)
    return dag, h, (u, big, w), sig, triple


def read_example(n, truth):
    """Source realizing every three-bit monotone truth table, by weight cuts."""
    src = DAG(n)
    weight = src.counts(src.x) + [0]*5
    odd = []
    for j in range(4):
        terms = [src.all(v for t, v in enumerate(src.x) if i >> t & 1)
                 for i in range(1 << n) if i.bit_count() == j and truth >> i & 1]
        odd.append(src.any([*terms, weight[j+1]]))
    src.out = read(src, [w for i in range(4) for w in (weight[i], odd[i])], 2)
    return src


def disjunction(width):
    """Three private copies. Each realizes both answers on both ranks."""
    src = DAG(3*width)
    ranks, odds = [], []
    for j in range(3):
        part = src.x[j*width:(j+1)*width]
        r = part[1]
        g = part[0] if width == 2 else src.plus(part[0], src.all(part[1:]))
        ranks.append(r)
        odds.append([src.plus(r, g), src.times(r, g)])
    even = src.counts(ranks)
    tests = [src.counts(odds[j]+ranks[:j]+ranks[j+1:]) for j in range(3)]
    levels = []
    for j in range(4):
        levels.extend((even[j], src.any(test[j+1] for test in tests)))
    src.out = read(src, levels, 2)
    return src


def chain_search(src, r, tail):
    """An ordinary circuit. Its signs will both be evaluated positively."""
    c = DAG(r)
    free, fixed = [], []
    for z in c.x:
        second = c.times(z, c.any(c.times(a, c.neg(y)) for a, y in zip(free, c.x)))
        later = 0
        for j in reversed(range(len(free))):
            before = free[j]
            free[j] = c.times(before, c.plus(c.neg(second), later))
            later = c.plus(later, before)
        free.append(c.neg(second))
        fixed.append(second)
    members = [[] for _ in range(r+1)]
    levels = [1]
    for a, b in zip(free, fixed):
        levels = [1] + [c.plus(p, c.times(a, q)) for p, q in zip(levels[1:]+[0], levels)]
        for j, word in enumerate(members):
            on = c.neg(levels[j+1]) if j+1 < len(levels) else 1
            word.append(c.plus(b, c.times(a, on)))

    # Intervals are inclusive indices of possible first acceptances.
    active = [(0, r+1, 1)]
    while any(l < h for l, h, _ in active):
        live = [(l, h, p) for l, h, p in active if l < h]
        pivot = [c.any(c.times(p, members[(l+h)//2][i]) for l, h, p in live)
                 for i in range(r)]
        v = [0, 1, *pivot, *tail]
        for op, a, b in src.gates:
            v.append(c.add(op, v[a], v[b]))
        yes = v[src.out]
        no = c.neg(yes)
        active = [(l, h, p) for l, h, p in active if l == h]
        for l, h, p in live:
            mid = (l+h)//2
            active.extend([(l, mid, c.times(yes, p)), (mid+1, h, c.times(no, p))])
    found = c.any(p for j, _, p in active if j <= r)
    selected = [c.any(c.times(p, members[j][i]) for j, _, p in active if j <= r)
                for i in range(r)]
    return c, [found, *selected]


def chained(src, r):
    assert r >= 6 and not r % 2 and r <= len(src.x)
    n = len(src.x)
    dag = DAG(n+r+2)
    xs = dag.x[:n]
    z = dag.x[n:n+r]
    b, a = dag.x[-2:]
    ranks = dag.counts(z)+[0]
    M = 1 << r
    D = (M+comb(r, r//2))//2
    K = (4*M+2)//3 - 2*D
    S = (2*M+1)//3
    # Boundary constants only. Use all words here for the small tests.
    by_weight = sorted(range(M), key=lambda word: (word.bit_count(), word))

    def skip(t):
        first = by_weight[t]
        j = first.bit_count()
        return dag.plus(ranks[j+1], dag.times(ranks[j], dag.at_least(z, first)))

    high = dag.times(a, b)
    big = dag.any([skip(D), dag.times(a, skip(K)), high])
    u = dag.plus(high, dag.times(a, skip(S)))
    before = [[1]]
    after = [[1]]
    for word, table in [(z, before), (z[::-1], after)]:
        for x in word:
            old = table[-1]
            table.append([1]+[dag.plus(i, dag.times(j, x)) for i, j in zip(old[1:]+[0], old)])
    dual = []
    for i in range(r):
        test = dag.any(dag.times(before[i][j], after[r-i-1][r//2-j])
                       for j in range(r//2+1) if j <= i and r//2-j <= r-i-1)
        dual.append((z[i], test))
    checks = []
    for tail in product((0, 1), repeat=n-r):
        circ, out = chain_search(src, r, tail)
        found, *selected = sign_pairs(circ, dag, dual, out)
        lower = [dag.plus(x, inv) for x, (_, inv) in zip(xs, selected)]
        upper = [x for x, bit in zip(xs[r:], tail) if bit]
        checks.append(dag.all([found[0], *lower, *upper]))
    w = dag.all([b, ranks[r//2], dag.any(checks)])
    sig = cuts(src, dag, xs)
    triple = integrate(dag, sig, u, big, w)
    return dag, r+2, (u, big, w), sig, triple


def test_compiler(src, compiled, expected):
    dag, h, (u, big, w), sig, triple = compiled
    n = len(src.x)
    H = 1 << h
    full = (1 << H)-1
    # x is fixed in the outer loop. The packed truth vector includes EVERY tape.
    coins = [sum(((1 << (1 << i))-1) << j
                 for j in range(1 << i, H, 2 << i)) for i in range(h)]
    assert sum(op == "!" for op, _, _ in dag.gates) == 1
    L = H//3
    seen = set()
    minimum = H
    for x in range(1 << n):
        bits = [x >> i & 1 for i in range(n)]
        frozen = src.evaluate(bits)
        f = frozen[src.out]
        assert f == expected(x)
        rank = 0
        for op, a, _ in src.gates:
            if op == "!":
                rank = 2*rank + frozen[a]
        col = 2*rank+f
        seen.add(col)
        v = dag.evaluate([full*y for y in bits]+coins, full)
        assert all(v[y] == full*int(col >= j) for j, y in enumerate(sig))
        assert v[u].bit_count() == L and v[big].bit_count() == 2*L
        assert not v[u] & ~v[big]
        extra = (v[w] & ~v[big]).bit_count()
        assert bool(extra) == bool(f)
        a, g, c = (v[y] for y in triple)
        assert not g & ~a and not c & ~g
        gate = [0, 0, v[u], v[u], v[big], v[big], full, full][col]
        assert g == gate
        target = [0, 2*L+extra, L, 2*L+extra, L, 2*L+1, L, H][col]
        assert v[dag.out].bit_count() == target
        correct = H-(v[dag.out] ^ (full*f)).bit_count()
        assert 3*correct >= 2*H
        minimum = min(minimum, correct)
    return 1 << (n+h), len(src.gates), len(dag.gates), minimum, H, len(seen)


def compiler_controls():
    functions = words = 0
    for t in range(256):
        if any((t >> x & 1) > (t >> (x | 1 << i) & 1)
               for x in range(8) for i in range(3)):
            continue
        source = read_example(3, t)
        words += test_compiler(source, paired(source), lambda x: t >> x & 1)[0]
        functions += 1
    assert functions == 20
    print("three-bit functions, data/coin pairs", functions, words)
    for width in (2, 3):
        source = disjunction(width)
        def expected(x):
            return any((x >> (i*width) & 1) or
                       (width == 3 and x >> (i*width+1) & 3 == 3) for i in range(3))
        for method in (["pairs", "chain"] if width == 2 else ["chain"]):
            compiled = paired(source) if method == "pairs" else chained(source, 6)
            result = test_compiler(source, compiled, expected)
            assert result[-1] == 8
            print("private OR", width*3, method, result)


def chain_controls():
    # Independent set partition, without the free-coordinate algorithm.
    chains = [[0]]
    words = 0
    for n in range(1, 13):
        bit = 1 << (n-1)
        extended = []
        for row in chains:
            extended.append(row + [row[-1] | bit])
            if len(row) > 1:
                extended.append([x | bit for x in row[:-1]])
        chains = extended
        assert sorted(x for row in chains for x in row) == list(range(1 << n))
        for row in chains:
            assert row[0].bit_count()+row[-1].bit_count() == n
            for x in row:
                fixed, free = 0, []
                for i in range(n):
                    if x >> i & 1 and any(not x >> j & 1 for j in free):
                        free.pop()
                        fixed |= 1 << i
                    else:
                        free.append(i)
                actual = [fixed + sum(1 << j for j in free[:k]) for k in range(len(free)+1)]
                assert actual == row
                words += 1
    for n in range(6, 200, 2):
        M = 1 << n
        D = (M+comb(n, n//2))//2
        K = (4*M+2)//3 - 2*D
        S = (2*M+1)//3
        L = (4*M-1)//3
        assert 0 <= K <= min(D, S) and 4*M-2*D-K == 2*L and 2*M-S == L
    print("chain words, even calibration lengths", words, len(range(6, 200, 2)))


def adverse():
    # Three-bit odd parity is not increasing. At x=011 one can encode
    # either singleton below it. This triggers spurious acceptance.
    src = read_example(3, sum(1 << x for x in range(8) if x.bit_count()%2))
    dag, h, (_, big, w), _, _ = paired(src)
    assert src.evaluate([1, 1, 0])[src.out] == 0
    bad = extra = 0
    for coin in range(1 << h):
        v = dag.evaluate([1, 1, 0] + [coin >> i & 1 for i in range(h)])
        bad += v[dag.out]
        extra += v[w] and not v[big]
    assert (extra, bad) == (4, 345) and 3*bad > (1 << h)
    print("nonmonotone adverse, extra words and incorrect outputs", extra, bad)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so all assertions are checked.")
    compiler_controls()
    chain_controls()
    adverse()
