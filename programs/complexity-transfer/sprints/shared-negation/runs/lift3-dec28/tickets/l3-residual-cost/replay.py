"""Count every gate in the interval construction and replay packed inputs."""
from collections import Counter
from itertools import product


def score(x, h):
    d = h.bit_length()
    return x + sum(((x >> i) << (i-d)) for i in range(d, h))


def rounds(h):
    n, d = 1 << h, h.bit_length()
    w = 3*n - 1
    for j in range(h+3):
        a, b = min(h, j+d), max(0, j-d-3)
        e = 2*(n >> a)-1 if a < h else 0
        assert (w << j) < 7*n
        yield j, w, a, b
        w = w//2 + e
    assert w == 0


def price(h, m, spans):
    # Excludes the rank table, local predicate gates and final readout.
    n, steps = 1 << h, h+3
    total = 2*((1 << steps)-1) + steps + 2*(n-1)
    total += m*(3*(n << steps)-1)
    total += sum(spans.values())
    for j, _, a, b in rounds(h):
        total += 2*((1 << a)-1) + 4*a
        total += sum(3*(1 << (j+i))-1 for i in range(a+1))
        total += sum(v for (i, f), v in spans.items() if b < i and f <= a)
    total += sum(3*(1 << (max(0, min(steps, i+h.bit_length()+3))+i-1))-1
                 for i in range(1, h+1))
    return total


class Net:
    """Each wire stores simultaneous evaluations. Even dead gates are counted."""
    def __init__(self, rows, h, m):
        self.size = self.nots = 0
        self.full = (1 << len(rows))-1
        self.h, self.m = h, m
        self.rank = [sum((r >= v) << j for j, (r, _) in enumerate(rows))
                     for v in range(m)] + [0]
        self.raw = [0, self.full] + [
            sum(bool((x >> i) & 1) << j for j, (_, x) in enumerate(rows))
            for i in range(max(x.bit_length() for _, x in rows) + 1)]
        self.ops = {}

    def gate(self, op, x, y=None):
        self.size += 1
        if op == '~':
            self.nots += 1
            return x ^ self.full
        assert y is not None and op in ('&', '|')
        return x & y if op == '&' else x | y

    def add(self, op, *args):
        i = len(self.ops) + len(self.raw)
        assert all(0 <= a < i for a in args)
        self.ops[i] = (op, args)
        return i

    def layers(self):
        anc, use, cuts = dict.fromkeys(range(len(self.raw)), 0), {}, []
        for i, (op, args) in self.ops.items():
            if op == '~':
                cuts.append((i, args[0]))
                anc[i] = len(cuts)
            else:
                anc[i] = max(anc[u] for u in args)
        self.cuts = cuts + [(None, 0)]*(self.h-len(cuts))
        assert len(self.cuts) == self.h
        for i in reversed(self.ops):
            op, args = self.ops[i]
            f = anc[i] if op == '~' else use.get(i, self.h+1)
            for u in args:
                use[u] = min(use.get(u, self.h+1), f)
        self.groups = [[] for _ in range(self.h+1)]
        self.spans = Counter()
        for i, (op, args) in self.ops.items():
            if op != '~':
                f = use.get(i, self.h+1)
                assert anc[i] < f
                self.groups[anc[i]].append((i, op, args, f))
                self.spans[anc[i], f] += 1

    def layer(self, v, i, a):
        for u, op, (x, y), f in self.groups[i]:
            if f <= a:
                v[u] = self.gate(op, v[x], v[y])

    def extend(self, flags, bit, comp):
        return [self.gate('&', f, d) for f in flags for d in (comp, bit)]

    def table(self, path, prefix, literal):
        out = None
        for lo, flag in path:
            for p, active in enumerate(prefix):
                v = self.gate('&', self.gate('&', flag, active), literal(lo, p))
                out = v if out is None else self.gate('|', out, v)
        return out

    def ask(self, path, flags, word, shift):
        def literal(lo, p):
            i = lo + shift - score(word(p), self.h)
            return self.rank[min(self.m, max(0, i))]
        return self.table(path, flags, literal)

    def replay(self):
        self.layers()
        h, one = self.h, self.full
        settled = dict(enumerate(self.raw))
        self.layer(settled, 0, h+1)
        exact, path = [one], [(0, one)]
        old = 0
        for j, w, a, b in [*rounds(h), (h+3, 0, h, h)]:
            # Correct rails at the permanent cuts and complete, shared layers.
            for i in range(old+1, b+1):
                out, u = self.cuts[i-1]
                z = lambda p: ((2*p+1) << (h-i))-1
                s = self.ask(path, exact, z, 0)
                assert s ^ settled[u] == one
                exact = self.extend(exact, settled[u], s)
                if out is not None:
                    settled[out] = s
                self.layer(settled, i, h+1)
            old = b
            if j == h+3:
                break
            current, prefix, pairs = settled.copy(), [one], []
            for i in range(1, a+1):
                out, u = self.cuts[i-1]
                z = lambda p: ((2*p+1) << (h-i))-(1 << (h-a))
                guess = self.ask(path, prefix, z, w//2+1)
                val = current[u]
                pairs.append((val, guess))
                comp = settled[out] if i <= b and out is not None else (
                    one if i <= b else guess)
                prefix = self.extend(prefix, val, comp)
                if i > b and out is not None:
                    current[out] = comp
                if i > b:
                    self.layer(current, i, a)
            tail = self.ask(path, prefix, lambda p: p << (h-a), w//2+1)
            for c, s in reversed(pairs):
                tail = self.gate('|', self.gate('&', c, s),
                                 self.gate('&', self.gate('|', c, s), tail))
            inverse = self.gate('~', tail)
            path = [(lo+delta, self.gate('&', active, bit)) for lo, active in path
                    for delta, bit in [(0, inverse), (w//2+1, tail)]]
        for r in range(self.m):
            flag = self.table(path, exact, lambda v, p: one if v == score(p, h)+r else 0)
            assert flag == self.rank[r] ^ self.rank[r+1]
        assert self.nots == h+3
        assert self.size == price(h, self.m, self.spans)
        gold = dict(enumerate(self.raw))
        for i, (op, args) in self.ops.items():
            x = gold[args[0]]
            gold[i] = (one ^ x) if op == '~' else (
                x & gold[args[1]] if op == '&' else x | gold[args[1]])
        assert gold == settled


def controls():
    cases = 0
    for h in range(7):
        n = 1 << h
        rows = list(product(range(n), range(n)))
        g = Net(rows, h, n)
        for i in range(h):
            g.add('~', i+2)
        g.replay()
        cases += len(rows)
    # Arbitrary monotone dependencies through three cuts, padding to four.
    # For each cut use one independent coefficient for every subset.
    rows = list(product(range(13), range(128)))
    g = Net(rows, 4, 13)
    cuts, nxt = [], 2
    for i in range(3):
        out = 0
        for mask in range(1 << i):
            term = nxt
            nxt += 1
            for j, cut in enumerate(cuts):
                if mask >> j & 1:
                    term = g.add('&', term, cut)
            out = g.add('|', term, out)
        cuts.append(g.add('~', out))
    g.add('|', cuts[-1], cuts[0])
    g.replay()
    cases += len(rows)
    # Expensive second-stage gate reused by EVERY later cut. With all
    # auxiliary bits zero the independent raw bits still realize all words.
    rows = list(product(range(32), range(128)))
    g = Net(rows, 5, 32)
    first = g.add('~', 2)
    shared = g.add('&', first, 7)
    for i in range(511):
        shared = g.add('&' if i % 2 == 0 else '|', shared, 7 + (i % 2))
    prev = first
    for i in range(1, 5):
        prev = g.add('~', g.add('|', 2+i, g.add('|', shared, g.add('&', prev, 7))))
    g.add('&', prev, shared)
    g.replay()
    assert g.spans[1, 2] >= 512
    print("packed gate cases", cases+len(rows), "shared example gates", g.size)


def scalar(h, p, r):
    y = score(p, h)+r
    lo = 0
    for j, w, a, b in rounds(h):
        assert lo <= y <= lo+w
        if b:
            assert w < 1 + ((1 << (h-b)) >> h.bit_length())
        t = lo+w//2+1
        approx = (p >> (h-a)) << (h-a)
        if score(approx, h)+r >= t:
            lo = t
    assert lo == y


if __name__ == '__main__':
    controls()
    count = 0
    for h in range(1, 33):
        n = 1 << h
        points = set(range(n)) if h <= 7 else {
            x for i in range(h+1) for t in (1 << i, n-(1 << i))
            for x in (t-1, t, t+1) if 0 <= x < n}
        for p in points:
            for r in points if h <= 7 else (0, 1, n-p-1, n//2, n-2, n-1):
                scalar(h, p, r)
                count += 1
    print("scalar cases", count)
