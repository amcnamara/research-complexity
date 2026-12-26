"""Three observed bits, two independent marks, exact signs and compiled squares.

The small quadrature is different from the source test. All radicals in
the real amplitudes are factored onto individual output edges, which the
square compiler can handle without a field extension.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod

DELTA = F(1, 2**32)
T = F(1, 16)
WORDS = tuple(product(range(2), repeat=3))
ONE = (F(1),)
ZERO = (F(0),)


def add(*terms):
    return tuple(sum(p[k] for p in terms if k < len(p))
                 for k in range(max(map(len, terms))))


def scale(x, p):
    return tuple(x*v for v in p)


def mul(p, q):
    r = [F(0)] * (len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i+j] += a*b
    return tuple(r)


def coeff(p, i):
    return p[i] if 0 <= i < len(p) else F(0)


def evaluate(p, t):
    return sum(v*t**i for i, v in enumerate(p))


def gaussian(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def quadrature():
    # With K = 2 on two adjacent vertices every A_p is linear in p.
    # Three factors suffice, hence exactness through degree three.
    nodes = [(2, 0), (-2, 0), (0, 2), (0, -2)]
    atoms = [(1, 0), (0, 1), (-1, -1)]  # divide by four
    power = [(1, 0)]*4
    for k in range(4):
        assert tuple(map(sum, zip(*power))) == (4*int(k == 0), 0)
        power = [gaussian(z, y) for z, y in zip(nodes, power)]
    for z, subset in zip(nodes, [{0}, {1, 2}, {0, 2}, {1}]):
        def group(wanted):
            real, imag = ONE, ZERO
            x = y = F(0)
            for i in sorted(wanted):
                r, s = (F(b, 4) for b in gaussian(z, atoms[i]))
                assert r*r+s*s <= 1
                x, y = x+r, y+s
                real, imag = (add(mul(real, (1, r)), mul(imag, (0, -s))),
                              add(mul(imag, (1, r)), mul(real, (0, s))))
            return x, y, real, imag
        u, v, a, b = group(subset)
        h, k, c, d = group(set(range(3))-subset)
        assert (u, v, h, k) == (F(1, 2), 0, -F(1, 2), 0)
        yield a, c
        yield b, scale(-1, d)


def source(r, zero):
    # A(i,s), B(s,j,k) have perturbation slices of rank r (k=0).
    # Oppositely skewed internal minima. The third bond has size two.
    minimum = F(1, 2**91), r*2**91
    mass_roots = [(F(1, 2**90), 2**25), (2**120, F(1, 2**15)),
                  (1, int(not zero))]
    def law(bit, value):
        if bit == 2:
            if zero and value:
                return {0: F(1, 3), 1: F(2, 3)}
            return {value: F(1)}
        if not value:
            return {r-1: F(1)}
        q = F(1, 2**(40+bit))
        return {bit: 1-q, r-1: q}

    weights, answer = {}, {}
    for w in WORDS:
        laws = [law(i, v) for i, v in enumerate(w)]
        roots = [q[b] for b, q in zip(w, mass_roots)]
        u = v = cross = raw = F(0)
        for s, i, j, k in product(range(r), *laws):
            a = F((i+1)*(s == i), r)
            b = F((r-j)*(s == (j+k) % r), r)
            prob = prod(p[l] for p, l in zip(laws, (i, j, k)))
            u += prob*a/r
            v += prob*b/r
            cross += prob*a*b/r
            entries = [p[l]*q*q for p, q, l in zip(laws, roots, (i, j, k))]
            raw += (prod(entries)*minimum[0]*(1+DELTA*a)
                    *minimum[1]*(1+DELTA*b))
        assert raw == (r*prod(roots))**2*(1+DELTA*(u+v)+DELTA**2*cross)
        weights[w] = (u, v, cross)
        answer[w] = raw
    assert any(z and z != x*y for x, y, z in weights.values())
    assert any(a == 0 for a in answer.values()) == zero
    return weights, answer, [(r*mass_roots[0][0], r*mass_roots[0][1]), *mass_roots[1:]]


def marks(p, q, weights):
    # E = p(y0*u+y1*v) + y0*y1*cross*q(y0*u+y1*v), before specialization.
    # Keep all letters (even zero entries) for each contributing mark.
    assert coeff(p, 0) == coeff(p, 1) == 0
    for k in range(2, max(len(p), len(q)+2)):
        for i in range(k+1):
            j = k-i
            a = coeff(p, k)*comb(k, i)
            b = coeff(q, k-2)*comb(k-2, i-1) if i*j else 0
            if not (a or b):
                continue
            table = {}
            for w, (u, v, cross) in weights.items():
                symbol = (w[:1] if i else ()) + (w[1:] if j else ())
                e = a*u**i*v**j
                if i*j:
                    e += b*u**(i-1)*v**(j-1)*cross
                assert table.setdefault(symbol, e) == e
                assert abs(e)*DELTA**k <= F(1, 2**(12*k))
            assert len(table) == 2**(int(bool(i))+2*int(bool(j)))
            for symbol, e in table.items():
                yield i, j, symbol, e*DELTA**k


class Gates:
    """Signed sums, products at two fixed splits and ordered same-scope cache."""

    def __init__(self, roots):
        self.ops = []
        self.pairs = {}
        self.mixed = 0
        self.basis = {}
        for w in WORDS:
            x, y, z = [self.put(1 << i, "L", (), tuple(row[t]*(w[i] == t)
                      for t in range(2))) for i, row in enumerate(roots)]
            self.basis[w] = self.times(x, self.times(y, z))

    def put(self, scope, op, args, weights=()):
        self.ops.append((scope, op, args, weights))
        return len(self.ops)-1

    def total(self, terms):
        ids, weights = zip(*terms)
        scope = self.ops[ids[0]][0]
        assert all(self.ops[i][0] == scope for i in ids)
        return self.put(scope, "S", ids, weights)

    def times(self, x, y):
        a, b = self.ops[x][0], self.ops[y][0]
        assert (a, b) in {(1, 6), (2, 4)}
        return self.put(a | b, "P", (x, y))

    def pair(self, x, y):
        if (x, y) in self.pairs:
            return self.pairs[x, y]
        a, op, u, v = self.ops[x]
        b, kind, s, t = self.ops[y]
        assert a == b
        if op == kind == "S":
            g = self.total([(self.pair(i, j), c*d) for i, c in zip(u, v)
                            for j, d in zip(s, t)])
        elif op == "S":
            self.mixed += 1
            g = self.total([(self.pair(i, y), c) for i, c in zip(u, v)])
        elif kind == "S":
            self.mixed += 1
            g = self.total([(self.pair(x, j), d) for j, d in zip(s, t)])
        elif op == kind == "P":
            g = self.times(*(self.pair(i, j) for i, j in zip(u, s)))
        else:
            assert op == kind == "L"
            g = self.put(a, "L", (), tuple(c*d for c, d in zip(v, t)))
        self.pairs[x, y] = g
        return g

    def edges(self, outputs):
        seen, todo, count = set(), list(outputs), 0
        while todo:
            i = todo.pop()
            if i not in seen:
                seen.add(i)
                kids = self.ops[i][2]
                todo.extend(kids)
                count += len(kids)
        return len(seen), count

    def compile(self, slots, answer):
        # Each slot carries its exterior squared multiplier. Materialize
        # one additional weighted sum gate per square including zero slots.
        outputs = [i for i, w in slots]
        assert all(self.ops[i][0] == 7 and w >= 0 for i, w in slots)
        count, edges = self.edges(outputs)
        squares = [self.total([(self.pair(i, i), w)]) for i, w in slots]
        final = self.total([(j, 1) for j in squares])
        cost = self.edges([final])[1]
        assert cost <= (count+edges)**2+2*len(slots)
        assert self.mixed
        for word in WORDS:
            values = []
            for scope, op, kids, coeffs in self.ops:
                if op == "L":
                    val = coeffs[word[scope.bit_length()-1]]
                elif op == "P":
                    val = values[kids[0]]*values[kids[1]]
                else:
                    val = sum(values[i]*k for i, k in zip(kids, coeffs))
                values.append(val)
            for (i, w), j in zip(slots, squares):
                assert values[j] == w*values[i]**2
            assert values[final] == answer[word]
        print("slots", len(slots), "amplitude edges with scales", edges+len(slots),
              "compiled edges including links", cost, "mixed calls", self.mixed)


def test(r, zero):
    weights, answer, roots = source(r, zero)
    g = Gates(roots)
    rows = list(quadrature())
    n = len(rows)
    assert n == 8 and any(any(v) for row in rows[1::2] for v in row)
    w = F(1, 4)
    unit = scale(w, add(*(mul(a, b) for a, b in rows)))
    assert unit[0] == 1 and not any(unit[1:])
    norm = scale(w, add(*(mul(a, a) for a, b in rows)))
    slots, support = [], set()
    for (a, b), (h, k) in product(rows, repeat=2):
        # J R_ij = p + y0*y1*cross*q. Each a,b,h,k omits sqrt(w).
        q = scale(n*w, mul(b, k))
        p = add(mul(add(ONE, (0, 1), norm), q),
                scale(-n*w, add(mul(b, h), mul(a, k))))
        entries = list(marks(p, q, weights))
        support.update((i, j) for i, j, _, e in entries if e)
        C = sum((e/T**(i+j))**2 for i, j, _, e in entries)
        S = sum(T**(2*(i+j)) for i, j in {(i, j) for i, j, _, _ in entries})
        assert C < 1 and S < 1
        for sign in [-1, 1]:
            # Expand the multiplier B = sqrt(L)*(a +/- h) in products of
            # one-bit indicators. These eight gates are shared across signs.
            coeffs, masks = {}, {}
            for word, (u, v, cross) in weights.items():
                t = DELTA*(u+v)
                coeffs[word] = evaluate(add(a, scale(sign, h)), t)
                assert sum(e for i, j, s, e in entries if
                           (word[:1] if i else ())+(word[1:] if j else ()) == s
                           ) == evaluate(p, t)+DELTA**2*cross*evaluate(q, t)

            def masked(symbol):
                if symbol not in masks:
                    masks[symbol] = g.total([(g.basis[x], coeffs[x]) for x in WORDS if
                        not symbol or (x[1:] if len(symbol) == 2 else x[:len(symbol)]) == symbol])
                return masks[symbol]

            base = masked(())
            sums = Counter()
            for i, j, symbol, e in entries:
                sums[symbol] += e
            image = g.total([(masked(s), e) for s, e in sums.items()] or [(base, 0)])
            # 2*(1 +/- E) = (1 +/- E)^2 + (1-S) + (1-C)E^2
            #                 + sum_l (b_l - c_l E)^2.
            # b_l = T^degree * indicator and c_l = e_l / T^degree.
            weight = w/(8*n)
            slots.append((g.total([(base, 1), (image, sign)]), weight))
            slots.extend([(base, weight*(1-S)), (image, weight*(1-C))])
            for i, j, symbol, e in entries:
                z = T**(i+j)
                slots.append((g.total([(masked(symbol), z), (image, -e/z)]), weight))
    assert (1, 1) in support and max(i+j for i, j in support) > 2
    print("r", r, "zero row", zero, "marks", len(support),
          "max degree", max(i+j for i, j in support))
    g.compile(slots, answer)


if __name__ == "__main__":
    test(5, False)
    test(67, True)
