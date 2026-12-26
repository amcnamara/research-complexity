"""Exact finite tests for the two switches. A signed literal gives a required bit."""
from collections import Counter
from itertools import product


def signs(x):
    return (x, -x)


def cube(*lits):
    p = frozenset(lits)
    return None if any(-x in p for x in p) else p


def assignments(n):
    for word in product(*map(signs, range(1, n+1))):
        yield frozenset(word)


def setbits(n, preferred):
    assert preferred is not None
    return preferred | frozenset(-j for j in range(1, n+1) if j not in preferred)


def poly(terms):
    ans = Counter()
    for c, p in terms:
        # Independent check by expansion at negative literals.
        q = Counter({frozenset(x for x in p if x > 0): c})
        for x in p:
            if x < 0:
                for w, b in list(q.items()):
                    q[w | {-x}] -= b
        ans.update(q)
    return {p: c for p, c in ans.items() if c}


class Guard:
    def __init__(self, raw):
        self.raw = raw
        self.n = max(abs(x) for r in raw for x in r)
        self.m = len(raw)
        assert self.m >= 2
        self.a, self.b, self.h = a, b, h = range(self.n+1, self.n+4)
        self.N = h + 2*self.m
        self.gs = list(range(h+1, h+1+self.m))
        self.ys = y = list(range(h+1+self.m, self.N+1))
        self.D = list(zip(y, [-j for j in y[1:]] + [y[0]]))
        self.sources = {}
        self.private = {}

        def add(key, p, vals):
            assert key not in self.sources
            self.sources[key] = cube(*p)
            self.private[key] = setbits(self.N, cube(*p, *vals))

        add(('zero',), (-a, -b), ())
        for i, (r, g, (u, v)) in enumerate(zip(raw, self.gs, self.D)):
            assert len(cube(*r)) == len(r)
            single = y[:i+1]
            add(('main', i), (a, g, *r), (-b, *single))
            for x in r:
                add(('test', i, x), (a, -b, g, -x),
                    (*single, *(z for z in r if z != x)))
            for e in (1, -1):
                cut = [e*z if j <= i else -e*z for j, z in enumerate(y)]
                jump = (e*u, e*v)
                add(('select', i, e), (a, *jump, -g), (-b, *cut))
                for f in (1, -1):
                    add(('same', i, e, f), (-a, b, *jump, f*g, f*h),
                        (*cut, *(f*t for t in self.gs)))
                add(('spoke', i, e), (b, e*g, -e*h),
                    (-a, *single, *(-e*t for t in self.gs if t != g)))
        assert len(set(self.sources.values())) == len(self.sources)
        for k, w in self.private.items():
            assert len(w) == self.N
            assert [t for t, p in self.sources.items() if p <= w] == [k]
        self.default = fixed = frozenset((a, b, h, *self.gs, *y))
        for k, p in self.sources.items():
            q = cube(*p, *fixed)
            if k[0] == 'main':
                assert q - fixed == frozenset(raw[k[1]])
            else:
                assert q is None

    def transport(self, old, slack):
        """Entries of old give multiplicity, source index and extra literals."""
        a, b, h = self.a, self.b, self.h
        lhs, rhs = [], [(1, frozenset())]

        def put(key, coeff, *ls):
            p = cube(*ls)
            if p is not None:
                assert self.sources[key] <= p, (key, p)
                lhs.append((coeff, p))

        put(('zero',), 1, -a, -b)
        for i, (r, g, (u, v)) in enumerate(zip(self.raw, self.gs, self.D)):
            for e, f in product((1, -1), repeat=2):
                s, z = e*f, (e*u, e*v, f*self.ys[0])
                for k in (1, -1):
                    put(('same', i, e, k), s, -a, b, *z, k*g, k*h)
                    put(('spoke', i, k), s, -a, b, *z, k*g, -k*h)
                    put(('spoke', i, k), k*s, a, b, *z, k*g, -k*h)
                    put(('select', i, e), s, a, k*b, *z, -g)
                put(('main', i), s, a, -b, *z, g, *r)
                for j, x in enumerate(r):
                    put(('test', i, x), s, a, -b, *z, g, *r[:j], -x)
        for c, i, extra in old:
            w = cube(*self.raw[i], *extra)
            g = self.gs[i]
            put(('main', i), c, a, b, g, *w)
            for k in (1, -1):
                put(('spoke', i, k), -k*c, a, b, k*g, -k*h, *w)
        for c, p in slack:
            assert c > 0
            rhs.append((c, cube(a, b, h, *p)))
        assert poly(lhs) == poly(rhs)
        return lhs, rhs

    def audit(self, old, slack, full=True):
        lhs, rhs = self.transport(old, slack)
        size = max(len(q) for _, q in lhs+rhs)
        if full:
            for w in assignments(self.N):
                assert any(p <= w for p in self.sources.values())
                assert sum(c for c, p in lhs if p <= w) == sum(c for c, p in rhs if p <= w)
        print(self.m, self.N, len(self.sources), len(lhs), len(rhs)-1,
              size, (1 << self.N) if full else 'polynomial expansion')


def run():
    for m in (2, 3, 4, 5):
        g = Guard([(1,), (-1,), (2,), (-2,), (1, -2, 3)][:m])
        k = 1 if m < 4 else (1 << 80) + 1
        old = [(k, 0, ()), (k, 1, ())]
        if k > 1:
            old += [(1-k, 2, ()), (1-k, 3, ())]
        g.audit(old, [])
        g.audit([(1, 0, ()), (1, 1, ()), (1, 0, (2,) if m > 2 else ())],
                [(1, (1, 2) if m > 2 else (1,))])
    # Repeated sources, mixed signs and a proper refinement with negative multiplier.
    r = [(1, -2, 3, -4), (1,), (-1,), (1,), (-1, 2, 3), (-1, -2, 3)]
    Guard(r).audit([(1, 1, ()), (1, 2, ()),
                    (7, 4, ()), (7, 5, ()), (-7, 2, (3,))], [], False)


if __name__ == '__main__':
    run()
