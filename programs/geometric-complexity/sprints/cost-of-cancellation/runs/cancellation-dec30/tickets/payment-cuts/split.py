"""Exact signed graph, monotone split and ordered payments. Standard Python only."""
from fractions import Fraction
from math import gcd, lcm


def lin(*terms):
    out = {}
    for a, form in terms:
        for i, v in form.items():
            out[i] = out.get(i, 0) + a*v
    return {i: v for i, v in out.items() if v}


def add(*args):
    return lin(*((1, f) for f in args))


def sub(a, b):
    return lin((1, a), (-1, b))


def dot(f, vals):
    return sum(v*vals[i] for i, v in f.items())


class Basis:
    """Exact row independence using integer elimination with primitive tails."""
    def __init__(self):
        self.rows = {}

    def insert(self, vec):
        if any(isinstance(x, Fraction) for x in vec):
            den = lcm(*(x.denominator for x in vec))
            vec = [int(den*x) for x in vec]
        for i in range(len(vec)):
            if vec[i] == 0:
                continue
            if i not in self.rows:
                g = gcd(*vec[i:])
                self.rows[i] = [v//g for v in vec[i:]]
                return True
            row = self.rows[i]
            a, b = row[0], vec[i]
            vec[i:] = [a*x-b*y for x, y in zip(vec[i:], row)]
            g = gcd(*vec[i:])
            if g > 1:
                vec[i:] = [x//g for x in vec[i:]]
        return False


def rank(rows):
    b = Basis()
    for row in rows:
        b.insert(list(row))
    return len(b.rows)


class Graph:
    def __init__(self, d):
        self.d = d
        self.x = [{i: 1} for i in range(d)]
        self.rows = []

    def hinge(self, row):
        self.rows.append(row)
        return {self.d+len(self.rows)-1: 1}

    def larger(self, x, y):
        return add(y, self.hinge(sub(x, y)))

    def finish(self, answer):
        self.out = answer
        self.n = len(self.rows)
        self.u = [{j: v for j, v in row.items() if j < self.d} for row in self.rows]
        self.c = [{j-self.d: v for j, v in row.items() if j >= self.d} for row in self.rows]
        self.o = [answer.get(i+self.d, 0) for i in range(self.n)]
        rho = list(map(abs, self.o))
        self.beta = [max(0, -v) for v in self.o]
        for i in reversed(range(self.n)):
            for j, v in self.c[i].items():
                rho[j] += abs(v)*rho[i]
                self.beta[j] += max(0, -v)*rho[i]
        self.rho = rho

    def forward(self, w):
        assert len(w) == self.d
        # Evaluate signed gaps and both nonnegative-dependence slots separately.
        h, s, m, n = [], [], [], []
        for u, c in zip(self.u, self.c):
            gap = dot(u, w)+dot(c, h)
            s.append(gap)
            h.append(max(0, gap))
            x, y = dot(u, w), 0
            for j, v in c.items():
                x += abs(v)*(m[j] if v > 0 else n[j])
                y += abs(v)*(n[j] if v > 0 else m[j])
            assert x-y == gap
            m.append(max(x, y))
            n.append(y)
            assert m[-1]-n[-1] == h[-1]
        q = sum(abs(v)*(n[i] if v > 0 else m[i]) for i, v in enumerate(self.o))
        assert q == sum(t*x for t, x in zip(self.beta, h))
        return dict(w=w, s=s, h=h, q=q, answer=dot(self.out, list(w)+h))

    def column(self, row, ties=0):
        # One immutable policy. Use the two nonnegative external loads first.
        t = [int(x > 0) if x != 0 else ties for x in row["s"]]
        a = [max(-x, 0) for x in self.o]
        dual = [max(x, 0) for x in self.o]
        b = [0]*self.n
        test = list(self.beta)
        slope = [0]*self.d
        for i in reversed(range(self.n)):
            assert a[i]+dual[i] == self.rho[i] and a[i] == test[i]
            b[i] = a[i]*t[i]
            right = a[i]-b[i]+dual[i]
            assert 0 <= b[i] <= a[i]
            for j, x in self.c[i].items():
                a[j] += abs(x)*(b[i] if x > 0 else right)
                dual[j] += abs(x)*(right if x > 0 else b[i])
                test[j] += x*b[i]
            for j, x in self.u[i].items():
                slope[j] += x*b[i]
        assert sum(u*v for u, v in zip(slope, row["w"])) == row["q"]
        return tuple(slope), a, b

    def payments(self, row, column):
        v, a, b = column
        w, s, h = row["w"], row["s"], row["h"]
        total, base, bypass, crossing = 0, 0, 0, 0
        stream = [0]
        # At step i, remove the earlier edges into i and add edges leaving i.
        for i in range(self.n):
            p = (h[i]-s[i])*b[i]+h[i]*(a[i]-b[i])
            assert p >= 0
            total += p
            base += h[i]*self.beta[i]
            bypass += dot(self.u[i], w)*b[i]
            crossing -= dot(self.c[i], h)*b[i]
            crossing += h[i]*sum(self.c[j].get(i, 0)*b[j] for j in range(i+1, self.n))
            assert total == base-bypass+crossing
            stream.append(total)
        assert crossing == 0 and total == row["q"]-sum(x*y for x, y in zip(v, w))
        return stream

    def cut_ranks(self, rows, columns):
        # Every stream entry is linear in (1,b). Select an exact basis once.
        basis = Basis()
        kept = [col for col in columns if basis.insert([1]+col[2])]
        data = [[self.payments(row, col) for col in kept] for row in rows]
        ranks = [rank([[x[k] for x in line] for line in data]) for k in range(self.n+1)]
        r = rank(row['w'] for row in rows)
        for k in range(self.n+1):
            crossing = rank([row.get(i, 0) for i in range(k)] for row in self.c[k:])
            assert ranks[k] <= r+1+crossing
        return ranks, len(kept)-1


def persistent_tie():
    # max([x]+,[y]+) is the base. Both zero hinges are tied on an open cone.
    for order in ((0, 1), (1, 0)):
        g = Graph(4)
        arms = {i: g.hinge(g.x[i]) for i in order}
        base = g.larger(arms[0], arms[1])
        e = g.larger(g.x[2], g.x[3])
        g.finish(add(base, g.hinge(sub(e, base))))
        open_prices = [[-1, -1, 3, 3], [2, 1, 3, 3], [1, 2, 3, 3]]
        rows = [g.forward([x, y, max(0, x, y), max(0, x, y)])
                for x in range(-2, 3) for y in range(-2, 3)]
        steps = []
        for t in (0, Fraction(1, 3), Fraction(1, 2), 1):
            cols = [g.column(g.forward(w), t) for w in open_prices]
            for row in rows:
                for col in cols:
                    g.payments(row, col)
            steps.append(g.payments(g.forward([2, 1, 2, 2]), cols[0]))
        assert len({tuple(s) for s in steps}) > 1 and len({s[-1] for s in steps}) == 1
    print("persistent tie: two orders, four fixed policies, 600 payment streams")


if __name__ == "__main__":
    persistent_tie()
