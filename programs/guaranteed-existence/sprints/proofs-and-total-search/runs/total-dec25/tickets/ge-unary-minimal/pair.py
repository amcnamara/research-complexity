"""One-extra-literal transfer. Every input clause is specified by its violation."""
from itertools import combinations, product

from guard import assignments, cube, poly, setbits, signs


class Pair:
    def __init__(self, raw):
        self.raw = raw
        m = len(raw)
        self.n = n = max(abs(x) for r in raw for x in r)
        self.t = t = n+1
        self.b = b = tuple(range(t+1, t+5))
        self.p = p = tuple(range(t+5, t+5+m))
        self.N = t+5+2*m
        self.y = y = tuple(range(t+5+m, self.N+1))
        self.sources = {}
        self.private = {}
        self.modes = modes = list(product(signs(1), repeat=2))
        self.off = tuple(-z for z in b)
        self.default = frozenset((*self.off, t, *p, *y))

        def source(k, lits, env):
            assert k not in self.sources
            self.sources[k] = cube(*lits)
            assert len(self.sources[k]) == len(lits)
            self.private[k] = setbits(self.N, cube(*lits, *env))

        for i, j in combinations(range(4), 2):
            source(('many', i, j), (b[i], b[j], *(-b[h] for h in range(j) if h != i)), ())
        for j, (u, v) in enumerate(modes):
            rest = self.off[:j] + self.off[j+1:]
            one = (*rest, b[j])
            for k in (0, m+1):
                for e in signs(1):
                    edge = (v*t, -y[0]) if k == 0 else (y[-1], v*t)
                    source(('end', j, k, e), (*one, *(e*z for z in edge)),
                           (*(e*z if k else -e*z for z in y), *(-u*z for z in p)))
            for i, r in enumerate(raw):
                pattern = (u*p[i], *r)
                for e in signs(1):
                    fill = (*(e*z if h <= i else -e*z for h, z in enumerate(y)),
                            *(-u*z for h, z in enumerate(p) if h != i))
                    source(('main', j, i, e), (*rest, v*e*t, *pattern), (b[j], *fill))
                    for d, x in enumerate(pattern):
                        source(('miss', j, i, e, d),
                               (*one, e*y[i], -e*y[i+1], *pattern[:d], -x),
                               (v*e*t, *fill))
        assert len(set(self.sources.values())) == len(self.sources)
        for k, p0 in self.sources.items():
            w = self.private[k]
            assert len(w) == self.N and [h for h, q in self.sources.items() if q <= w] == [k]
            proj = cube(*p0, *self.default)
            if proj is not None:
                assert k[0] == 'main' and proj - self.default == frozenset(raw[k[2]])
        for i in range(m):
            assert sum(k[0] == 'main' and k[2] == i and p0 <= self.default | set(raw[i])
                       for k, p0 in self.sources.items()) == 2

    def certificate(self, weights, slack):
        lhs = []
        rhs = [(1, frozenset())] + [(c, cube(*self.off, *w)) for c, w in slack]
        assert all(c > 0 for c, _ in rhs)
        for k, p in self.sources.items():
            def put(c, *ls):
                q = cube(*p, *ls)
                assert p <= q and len(q-p) == len(ls) <= 1
                if c:
                    lhs.append((c, q))

            if k[0] == 'main':
                _, j, i, start = k
                put(start, self.y[i])
                put(-start, self.y[i+1])
                if self.modes[j][1] == 1:
                    put(weights[i], -self.b[j])
            elif k[0] == 'miss':
                _, j, i, e, d = k
                put(e, self.modes[j][1]*self.t)
                put(-e, -self.modes[j][1]*self.t)
            else:
                put(1)
        assert poly(lhs) == poly(rhs)
        return lhs, rhs

    def audit(self, weights, slack, exhaustive=False):
        lhs, rhs = self.certificate(weights, slack)
        doubles = 0
        if exhaustive:
            for w in assignments(self.N):
                failures = sum(p <= w for p in self.sources.values())
                assert failures >= 1
                doubles += failures > 1
                assert sum(c for c, p in lhs if p <= w) == sum(c for c, p in rhs if p <= w)
            assert doubles > 0
        print('variables, clauses, proof terms, degree, inputs, overlapping inputs',
              self.N, len(self.sources), len(lhs), max(len(p) for _, p in lhs+rhs),
              (1 << self.N) if exhaustive else 0, doubles)


def run():
    for raw in ([(1,), (-1,)], [(1,), (-1,), (2,), (-2,)]):
        formula = Pair(raw)
        k = 1 if len(raw) == 2 else (1 << 80) + 1
        formula.audit([k, k, 1-k, 1-k], [], True)
        formula.audit([2, 1, 0, 0], [(1, (1,))], True)
    raw = [(1,), (-1,), (1,), (1, -2, 3, 4, -5, -6, 7, -8)]
    f = Pair(raw)
    f.audit([-12, 1, 13, 0], [])
    f.audit([1, 1, 0, 1], [(1, raw[-1])])


if __name__ == '__main__':
    run()
