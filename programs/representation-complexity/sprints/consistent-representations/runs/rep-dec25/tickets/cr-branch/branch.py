"""Exact checks of the dyadic correction. Python 3.12, standard library only."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod
from random import Random


def ceilroot(r, p):
    return next(a for a in range(1, r+1) if a**p >= r)


def step(depth, width):
    h = F(1)
    for d in range(depth):
        h /= 8*ceilroot(width, 2**(d+1))
    p = 2**(depth+1)
    return p, h, ceilroot(width, p)


def grid(x, bins):
    if not x:
        return F(0)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    k -= (F(2)**k > x)
    tick = F(2)**k / bins
    result = -(-x // tick) * tick
    assert x <= result <= x*(1+F(1, bins))
    return result


def contract(t, a, b):
    return tuple(sum(row[j][k]*u*v for j, u in enumerate(a) for k, v in enumerate(b))
                 for row in t)


def errors(g, f, h):
    return tuple((1-x/y)/h if y else F(0) for x, y in zip(g, f, strict=True))


def join(t, f, left, right, x, y, p, h, a):
    """Returns scaled parent errors and a list of (squared weight, amplitude).
    x,y may be exact rationals or formal polynomials in exact child messages.
    """
    rho, lam = F(1, a**p), h/(64*a)
    lslack, rslack = [F(1, 4)]*len(x), [F(1, 4)]*len(y)
    base = F(1, 2)
    out, terms = [], []
    for i, row in enumerate(t):
        if not f[i]:
            out.append(F(0))
            continue
        w = [(j, k, row[j][k]*left[j]*right[k]/f[i])
             for j, k in product(range(len(x)), range(len(y)))]
        s = sum(c for _, _, c in w)
        d = a*(1-s)/h
        assert 0 <= d <= F(1, 8) and s <= 1
        obs = [(d, F(1))]
        base -= rho*(d+s/8)
        for j, k, c in w:
            if not c:
                continue
            obs.extend([(c/8, x[j]), (c/8, y[k]), (lam*c, -x[j]*y[k])])
            lslack[j] -= rho*c*(F(1, 16)+lam/2)
            rslack[k] -= rho*c*(F(1, 16)+lam/2)
            xl, yr = x[j]**p, y[k]**p
            terms.extend([(rho*c/16, xl-1), (rho*c/16, yr-1),
                          (rho*c*lam/2, xl-yr)])
        rest = 1-sum(c for c, _ in obs)
        assert rest >= 0
        obs.append((rest, F(0)))
        u = sum(c*v for c, v in obs)
        out.append(u*F(1, a))
        for c, v in obs:
            q, scale, factor = p, 1, F(1)
            while q >= 2:
                q //= 2
                terms.append((rho*c*scale, factor*(v**q-u**q)))
                if q > 1:
                    factor *= u**(q//2)
                    scale *= 2
    terms.append((base, F(1)))
    terms.extend((c, v**p) for c, v in zip(lslack+rslack, x+y, strict=True))
    assert all(c >= 0 for c, _ in terms)
    return tuple(out), terms


def numeric():
    rng = Random(214)
    count = zeros = 0
    for depth, width in product(range(5), (1, 2, 3, 5)):
        p, h, a = step(depth, width)
        small = h/(8*a)
        for _ in range(20):
            def inputs():
                rounded = tuple(F(rng.randrange(5), 4) for _ in range(width))
                true = tuple(v*(1-small*F(rng.randrange(8), 7)) for v in rounded)
                return rounded, true, errors(true, rounded, small)
            fl, gl, x = inputs()
            fr, gr, y = inputs()
            t = [[[F(rng.randrange(3), 2) for _ in x] for _ in y] for _ in x]
            raw, g = contract(t, fl, fr), contract(t, gl, gr)
            f = tuple(grid(v, int(1/small)) for v in raw)
            zeros += f.count(0)
            z, terms = join(t, f, fl, fr, x, y, p, h, a)
            assert z == errors(g, f, h)
            ev = 1 - sum(v**p for v in z)
            sub = 2 - sum(v**(2*p) for v in x+y)
            assert ev == sub/4 + sum(c*v*v for c, v in terms)
            count += 1
    # No two fixed quadratic child budgets dominate the quartic on all reals.
    assert (1-10*10)**2 > 1+2*(1-10)**2
    print("joins", count, "zero rows", zeros, "parent exponents 2 through 32")


class Poly:
    """Sparse polynomial, with a sorted tuple of variable indices per monomial."""
    def __init__(self, terms):
        self.terms = {m: v for m, v in terms.items() if v}

    @staticmethod
    def of(v):
        return v if isinstance(v, Poly) else Poly({(): F(v)})

    def __add__(self, other):
        z = defaultdict(F, self.terms)
        for m, v in Poly.of(other).terms.items():
            z[m] += v
        return Poly(z)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -v for m, v in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        z = defaultdict(F)
        for m, u in self.terms.items():
            for n, v in Poly.of(other).terms.items():
                z[tuple(sorted(m+n))] += u*v
        return Poly(z)

    __rmul__ = __mul__

    def __truediv__(self, q):
        return self * (F(1)/q)

    def __pow__(self, n):
        return prod([self]*n, start=Poly.of(1))


def variables(start, n):
    return tuple(Poly({(i,): F(1)}) for i in range(start, start+n))


class Graph:
    """Smooth sums and binary products. A pair materializes the actual square."""
    def __init__(self):
        self.nodes = []

    def put(self, op, scope, kids, weights):
        self.nodes.append((op, scope, kids, weights))
        return len(self.nodes)-1

    def table(self, bit, val):
        return self.put("table", bit, (), tuple(val))

    @cache
    def mul(self, i, j):
        return self.put("mul", (self.nodes[i][1], self.nodes[j][1]), (i, j), ())

    def add(self, terms):
        kids, weights = zip(*terms)
        scope = self.nodes[kids[0]][1]
        assert all(self.nodes[k][1] == scope for k in kids)
        return self.put("sum", scope, kids, weights)

    @cache
    def pair(self, i, j):
        op, s, x, u = self.nodes[i]
        oq, t, y, v = self.nodes[j]
        assert s == t
        if op == oq == "sum":
            return self.add([(self.pair(ix, iy), a*b)
                             for ix, a in zip(x, u) for iy, b in zip(y, v)])
        if op == "sum":
            return self.add([(self.pair(ix, j), a) for ix, a in zip(x, u)])
        if oq == "sum":
            return self.add([(self.pair(i, iy), a) for iy, a in zip(y, v)])
        if op == "mul":
            return self.mul(self.pair(x[0], y[0]), self.pair(x[1], y[1]))
        return self.table(s, [a*b for a, b in zip(u, v)])

    def edges(self, outputs):
        seen, todo = set(), list(outputs)
        while todo:
            i = todo.pop()
            if i not in seen:
                seen.add(i)
                todo.extend(self.nodes[i][2])
        return sum(len(self.nodes[i][2]) for i in seen)

    def evaluate(self, bits):
        val = []
        for op, scope, kids, weights in self.nodes:
            if op == "table":
                val.append(weights[bits[scope]])
            elif op == "mul":
                val.append(val[kids[0]]*val[kids[1]])
            else:
                val.append(sum(val[k]*w for k, w in zip(kids, weights)))
        return val


def build(graph, leaves, tensors, tree, depth, bins):
    """Leaves are bit positions. Split by local and terminal labels in this replay.
    Each port of a term is a circuit masked by its node's rounded message.
    """
    if isinstance(tree, int):
        rows = leaves[tree]
        labels = sorted(set(rows))

        @cache
        def mono(f, m):
            return graph.table(tree, [prod((v[i] for i in m), start=F(1)) if v == f else F(0)
                                      for v in rows])

        return labels, mono, [(F(1), {f: mono(f, ()) for f in labels})]

    a, b = tree
    ls, lm, lterms = build(graph, leaves, tensors, a, depth+1, bins)
    rs, rm, rterms = build(graph, leaves, tensors, b, depth+1, bins)
    t = tensors[tree]
    idx = {(l, r): tuple(grid(x, bins) for x in contract(t, l, r))
           for l, r in product(ls, rs)}
    labels = sorted(set(idx.values()))
    nl, nr = len(ls[0]), len(rs[0])
    gl, gr = variables(0, nl), variables(nl, nr)
    gv = contract(t, gl, gr)

    def expand(l, r, poly):
        for m, c in Poly.of(poly).terms.items():
            left = tuple(j for j in m if j < nl)
            right = tuple(j-nl for j in m if j >= nl)
            yield graph.mul(lm(l, left), rm(r, right)), c

    @cache
    def mono(f, m):
        q = prod((gv[i] for i in m), start=Poly.of(1))
        parts = [part for (l, r), label in idx.items() if f == label
                 for part in expand(l, r, q)]
        if not parts:
            parts = [(graph.mul(lm(ls[0], ()), rm(rs[0], ())), F(0))]
        return graph.add(parts)

    terms = []
    for left, children in ((True, lterms), (False, rterms)):
        for cost, ports in children:
            by_label = defaultdict(list)
            for (l, r), label in idx.items():
                if left and l in ports:
                    by_label[label].append((graph.mul(ports[l], rm(r, ())), F(1)))
                if not left and r in ports:
                    by_label[label].append((graph.mul(lm(l, ()), ports[r]), F(1)))
            terms.append((cost/4, {f: graph.add(v) for f, v in by_label.items()}))

    p, h, A = step(depth, 2)
    for (l, r), label in idx.items():
        x, y = errors(gl, l, h/(8*A)), errors(gr, r, h/(8*A))
        _, pieces = join(t, label, l, r, x, y, p, h, A)
        for cost, poly in pieces:
            if cost and Poly.of(poly).terms:
                terms.append((cost, {label: graph.add(list(expand(l, r, poly)))}))
    if depth == 0:
        for f in labels:
            if f[0]:
                terms.append((1/f[0]**2, {f: mono(f, (0,))}))
    return labels, mono, terms


def run_example(zero):
    tiny = F(1, 2**24)
    leaves = [((F(1), F(1)), (1-tiny, 1-3*tiny)),
              ((F(1), F(0)), (F(0), F(0)) if zero else (F(0), F(1))),
              ((F(1), F(1)), (1-5*tiny, 1-tiny)),
              ((F(1), F(0)), (F(0), F(1)))]
    tree = ((0, 1), (2, 3))
    tensors = {(0, 1): [[[1, 1], [1, 0]], [[0, 1], [1, 1]]],
               (2, 3): [[[1, 0], [0, 1]], [[1, 1], [1, 0]]],
               tree: [[[1, 2], [0, 1]]]}
    bins = 8*7*16**2*2
    graph = Graph()
    labels, _, lists = build(graph, leaves, tensors, tree, 0, bins)
    # A unary sum of weight sqrt(c) on an amplitude pairs with itself
    # to give a unary sum of weight c. Keep both edge charges.
    pairs = [(cost*f[0]/2, i) for cost, ports in lists for f, i in ports.items() if f[0]]
    squares = [graph.add([(graph.pair(i, i), c)]) for c, i in pairs]
    root = graph.add([(i, F(1)) for i in squares])
    mixed, zeroes = set(), 0
    for x in product((0, 1), repeat=4):
        def exact(v):
            if isinstance(v, int):
                return leaves[v][x[v]]
            return contract(tensors[v], exact(v[0]), exact(v[1]))

        def rounded(v):
            return tuple(grid(vj, bins) for vj in exact(v))

        u, v = tree
        mixed.add((errors(exact(u), rounded(u), F(1, 16))[0],
                   errors(exact(v), rounded(v), F(1, 16))[0]))
        q = exact(tree)[0]
        zeroes += not q
        vals = graph.evaluate(x)
        assert all(vals[j] == c*vals[i]**2 for (c, i), j in zip(pairs, squares))
        assert vals[root] == q
    assert len(mixed) >= 4 and bool(zeroes) == zero
    print("16 inputs, root labels, mixed error pairs, zero inputs, squares,",
          "shared amplitude / shared compiled / separate compiled edges",
          len(labels), len(mixed), zeroes, len(pairs),
          graph.edges([i for _, i in pairs])+len(pairs), graph.edges([root]),
          sum(graph.edges([i])+1 for i in squares))


if __name__ == "__main__":
    numeric()
    run_example(False)
    run_example(True)
