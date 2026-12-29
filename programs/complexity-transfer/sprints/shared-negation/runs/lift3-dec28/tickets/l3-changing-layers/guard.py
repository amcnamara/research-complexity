"""Literal guard layout on parallel bits. All costs include dummy terms."""
from itertools import product
from random import Random


def levels(m, q, plus, minus):
    # Longest weighted paths with mandatory changes only on conflicts.
    a = [[0]*(q+1) for _ in range(m)]
    for r, row in enumerate(a):
        for t in range(q+1):
            if r:
                row[t] = a[r-1][t]+1
            if t:
                row[t] = max(row[t], row[t-1])
            for U, V in zip(plus, minus):
                if (r, t) in V:
                    for x, j in U:
                        if x == r and j < t:
                            row[t] = max(row[t], row[j]+1)
    return a


def price(m, q, plus, J):
    K, n = m*(q+1), 1 << (J-1).bit_length()
    return (2*q*q + 2*q*(q-1)**2 + K + (J-1)*(2*K-1)
            + 4*(n-1) + 2*K-m + sum(3*len(P)-1 for P in plus if P))


class Layout:
    def __init__(self, rows):
        self.one = (1 << len(rows))-1
        self.size = self.no = 0

    def both(self, x, y):
        self.size += 1
        return x & y

    def either(self, x, y):
        self.size += 1
        return x | y

    def union(self, xs):
        it = iter(xs)
        x = next(it, 0)
        for y in it:
            x = self.either(x, y)
        return x

    def unary(self, xs):
        t = [self.one]+[0]*len(xs)
        for x in xs:
            t = [self.one]+[self.either(t[i], self.both(t[i-1], x))
                            for i in range(1, len(t))]
        return t+[0]

    def select(self, tests):
        depth = (len(tests)-1).bit_length()
        flags = [self.one]
        for k in range(depth-1, -1, -1):
            b = self.union(self.both(v, tests[(2*i+1) << k]
                                     if ((2*i+1) << k) < len(tests) else 0)
                           for i, v in enumerate(flags))
            self.no += 1
            self.size += 1
            flags = [self.both(v, x) for v in flags for x in [self.one ^ b, b]]
        return flags

    def run(self, raw, z, a, plus):
        m, q, J = len(a), len(z), a[-1][-1]+1
        t = self.unary(z)
        sub = [self.unary(z[:i]+z[i+1:]) for i in range(q)]
        corners = {(r, j): self.both(raw[r], t[j])
                   for r in range(m) for j in range(q+1)}
        tests = [self.one] + [
            self.union(self.both(v, self.one if a[r][j] >= h else 0)
                       for (r, j), v in corners.items()) for h in range(1, J)]
        flags = self.select(tests)
        ranks = [self.union(self.both(corners[r, j], flags[a[r][j]])
                            for j in range(q+1)) for r in range(m)]
        inv = [self.union(self.both(self.both(raw[r], flags[a[r][j]]), sub[i][j])
                          for r, j in P) for i, P in enumerate(plus)]
        assert self.no == (J-1).bit_length()
        assert self.size == price(m, q, plus, J)
        return ranks, inv


def test(m, q, requests):
    rows = list(product(range(m), range(1 << q)))
    pack = lambda pred: sum(int(pred(r, x)) << i for i, (r, x) in enumerate(rows))
    raw = [pack(lambda r, x: r >= j) for j in range(m)]
    bits = [pack(lambda r, x: (x >> i) & 1) for i in range(q)]
    plus, minus = [set() for _ in bits], [set() for _ in bits]
    for (r, x), need in zip(rows, requests, strict=True):
        for i in range(q):
            if (need >> i) & 1:
                (minus if (x >> i) & 1 else plus)[i].add((r, x.bit_count()))
    a = levels(m, q, plus, minus)
    gates = Layout(rows)
    ranks, inv = gates.run(raw, bits, a, plus)
    for r, f in enumerate(ranks):
        assert f == pack(lambda j, x: j == r)
    for i, b in enumerate(bits):
        mask = sum(((need >> i) & 1) << j for j, need in enumerate(requests))
        assert (inv[i] ^ b) & mask == mask
    return a[-1][-1]+1


if __name__ == '__main__':
    seen = trials = 0
    for m in (1, 2, 3):
        for q in (0, 1, 2):
            n = m << q
            if q*n <= 13:
                for wants in product(range(1 << q), repeat=n):
                    test(m, q, wants)
                    trials += 1
                    seen += n
    rng = Random(31)
    for m in range(1, 7):
        for q in range(1, 9):
            n = m << q
            assert test(m, q, [(1 << q)-1]*n) == m+q
            assert test(m, q, [0]*n) == m
            for _ in range(12):
                test(m, q, [rng.randrange(1 << q) for _ in range(n)])
            trials += 14
            seen += n*14
    print("layouts", trials, "cases", seen)
