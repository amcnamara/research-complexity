"""Test the common fixed word and implement every cut in one binary DAG.

A wire holds one truth-table column. Each AND or OR adds one gate, even
when its result happens to equal a previous column. Fan-out is free.
"""
from envelope import clip


class Cube:
    def __init__(self, m):
        self.m = m
        self.all = (1 << (1 << m))-1
        self.cost = 0
        self.x = [self.col(lambda x, i=i: (x >> i) & 1) for i in range(m)]

    def col(self, pred):
        return sum(1 << x for x in range(1 << self.m) if pred(x))

    def AND(self, x, y):
        self.cost += 1
        return x & y

    def OR(self, x, y):
        self.cost += 1
        return x | y

    def count(self, bits):
        row = [self.all] + [0] * (self.m+1)
        for x in bits:
            row = [self.all] + [self.OR(row[i], self.AND(row[i-1], x))
                                for i in range(1, self.m+1)] + [0]
        return row

    def step(self, x, length):
        # Drop coordinate zero. A run at 3,... propagates a zero from
        # coordinate one. All positions survive here if bit one is high
        # and the rule below is enabled by the local true pair.
        out = [0] + x[1:]
        for i in range(3, length+3):
            prior = x[1] if i == 3 else x[i-1]
            out[i] = self.AND(x[i], self.OR(prior, x[1]))
        return out

    def layer(self, y, t, omitted):
        # An exact two-sign source with a redundant consistency check.
        ans = self.OR(y[0], self.AND(y[1], y[2]))
        for bit, neg in zip(y, omitted):
            ans = self.AND(ans, self.OR(bit, neg[t]))
        return ans

    def head(self, y, b, c):
        return self.OR(y[0], self.OR(self.AND(b, self.OR(y[2], c)), self.AND(y[1], c)))

    def sign(self, y, table, t, r, s):
        # One diagonal threshold of (3) with E_t containing an extra
        # high-weight tail, since no other peak can reach m-t > 0.
        if t == self.m:
            return self.all
        return self.OR(self.AND(table[t], self.AND(y[1], y[2])),
                       table[min(self.m+1, t+2*r-s)])

    def cuts(self, r, s, length):
        # Two children, spans s and s-1. At a negative fixed point the
        # second can lose another bit, hence both have effective cap s.
        x, y, m = self.x, self.x, self.m
        streams = []
        for _ in range(m):
            streams.append(y)
            y = self.step(y, length)
        assert y == streams[-1] or m == 1
        table = self.count(y)
        omitted = [self.count(y[:i]+y[i+1:]) for i in range(m)]
        k, d = 2, 2*r-s-1
        prefix = self.all
        tests = {}
        for t in range(k, m+1):
            prefix = self.AND(prefix, self.head(y, self.sign(y, table, t, r, s),
                                                self.sign(y, table, t, r, s-1)))
            tests[t] = prefix
        p = 0
        pairs = []
        while p <= m:
            if p < k+s+1:
                local = self.layer(y, p, omitted)
                end = p
            else:
                local = tests[p]
                end = min(m, p+d)
            match = self.OR(x[0], local)
            pairs.append((table[p], self.OR(table[end+1], self.AND(table[p], match))))
            p = end+1
        # Independent set interpretation on all words.
        dense = fresh = traces = 0
        for raw in range(1 << m):
            z = raw
            for stream in streams:
                assert z == sum(((col >> raw) & 1) << i for i, col in enumerate(stream))
                z = direct(z, length)
                traces += 1
            assert direct(z, length) == z and (z & raw) == z
            w = z.bit_count()
            fresh += (raw != z)
            dense += (w >= k+s+1)
            assert truth(raw) == bool(raw & 1 or truth(z))
            j = w if w < k+s+1 else k+s+1+(w-k-s-1)//(d+1)
            score = 2*j+truth(raw)
            for i, (even, odd) in enumerate(pairs):
                assert (even >> raw) & 1 == (score >= 2*i)
                assert (odd >> raw) & 1 == (score >= 2*i+1)
        return dense, fresh, traces, 2*len(pairs)*(1 << m)


def truth(x):
    return bool((x & 1) or (x & 6 == 6))


def direct(x, length):
    out = x & ~1
    if not (x & 2):
        for i in range(3, 3+length):
            if i == 3 or not ((x >> (i-1)) & 1):
                out &= ~(1 << i)
    return out


def child_checks(m, r, s, length):
    checks = extra = 0
    for x in range(1 << m):
        w = x.bit_count()
        y = direct(x, length)
        levels = [0, 0]
        for v in range(m+r+1):
            bits = []
            for j, short in enumerate([s, s-1]):
                # For true words needing the children, y is exactly x.
                # On a negative the second map can also delete bit two.
                z = y
                if j and not ((x & 2) or v == m+r):
                    z &= ~4
                    extra += (y == x and y != z and v == m+r-w)
                a = max((max(0, m-t-2*max(0, m-t-v)) for t in range(m+1)
                         if (x & 6 == 6 and w >= t) or w >= t+2*r-short), default=0)
                if v:
                    assert 0 <= a-levels[j] <= 2
                levels[j] = a
                assert (a >= v) == (v == 0 or (v <= m and
                        ((x & 6 == 6 and w >= m-v) or w >= m-v+2*r-short)))
                bits.append(clip(m, short, z.bit_count(), a, truth(z)))
            b, c = bits
            head = bool((x & 1) or (b and ((x & 4) or c)) or ((x & 2) and c))
            assert clip(m, r, w, v, head) == clip(m, r, w, v, truth(x))
            checks += 1
    return checks, extra


def sharp():
    count = errs = 0
    for m in range(3, 9):
        for r in range(1, m-1):
            for x in range(1 << m):
                w, h = x.bit_count(), bool(x & 1)
                for u in range(m+r+1):
                    z = x if h or u == m+r else x & ~2
                    a = min(m+r-1, max(0, u-1+bool(x & 3)))
                    child = clip(m, r-1, z.bit_count(), a, bool(z & 1))
                    assert clip(m, r, w, u, child) == clip(m, r, w, u, h)
                    count += 1
                    if not h and x & 2 and w >= 1+r and u == m+r-w:
                        assert a >= u and not child and z.bit_count()+1 == w
                        assert all(min(m+r-1, m-t) >= m-t for t in range(1, w-r+1))
                        errs += 1
    return count, errs


if __name__ == "__main__":
    total = [0]*6
    cases = 0
    biggest = 0
    for m in range(5, 11):
        for r in range(2, 5):
            for s in range(1, r):
                for length in {1, m-3}:
                    net = Cube(m)
                    row = net.cuts(r, s, length) + child_checks(m, r, s, length)
                    total = [a+b for a, b in zip(total, row)]
                    cases += 1
                    biggest = max(biggest, net.cost)
    print("circuits, biggest gate count", cases, biggest)
    print("dense, changes, steps, cuts, paired child rows, extra losses", *total)
    print("sharp rows, wrong signs", *sharp())
