"""One fixed rational tape for each of (19)-(21) and (23)-(26).

Two payloads, three selectors each, two endpoints, one pair in each
payload and two positive lengths per side. Compare against full word
enumeration and coherent derivatives. Use walls.py for the reverse pass.
"""

from itertools import combinations, product

from walls import (Q, Random, Wire, absolute, forward, hinges, larger, norm, run,
                   smaller, top, zrank)
from replay import sorter

N, L, W, K = 40, 8, 8, 5
PAYLOADS = (range(2, 5), range(5, 8))
ETA = Q(1, 16)
EPS = ETA/(2*W)


def table(i):
    a = 32 + 4*(i >= 5)
    return range(a, a+4)


def coordinates(i):
    if i < 2:
        return [i]
    a = W+4*(i-2)
    return [i]+list(range(a, a+4))


def options(i):
    if i < 2:
        yield [i]
        return
    r, t = coordinates(i), table(i)
    for j, k in product(range(3), repeat=2):
        v = [i]
        if j:
            v.append(r[j])
        if k:
            v.append(r[2+k])
        if j*k:
            v.append(t[2*(j-1)+k-1])
        yield v


def total(x, v):
    return sum((x[j] for j in v), 0*x[0])


def truth(x, ray):
    modes = [max((total(x, v), total(ray, v), v) for v in options(i)) for i in range(W)]
    return sorted(modes, reverse=True)


def relay(x, bit):
    return larger(-1*bit, smaller(bit, x))


def mask(x, b, scale):
    h = 4*(2*b-scale)
    a, c = (x+h).pos(), h.pos()
    return a-c, {a.key, c.key}


class Model:
    def original(self, w):
        start = len(self.tape)
        items = [total(w, v) for i in range(W) for v in options(i)]
        out = 2*top(items)-top(reversed(items))
        gates = set(hinges(self.tape, start))
        self.calls.append(gates)
        self.silent.update(gates)
        return out

    def value(self, r, table4):
        a, x1, x2, y1, y2 = r
        border = top([0*a, x1, x2, y1, y2])
        start = len(self.tape)
        interior = top([x1+y1+table4[0], x1+y2+table4[1],
                        x2+y1+table4[2], x2+y2+table4[3]])
        self.trees.update(hinges(self.tape, start))
        return a + larger(border, interior)

    def selected(self, group):
        x = self.x
        offsets, _ = sorter([x[i] for i in group], False)
        low, second, high = offsets
        width, spread = second-low, high-second
        marks = [smaller(width, (x[i]-low).pos()) for i in group]
        keys = [j*width-4*mark for j, mark in enumerate(marks)]
        _, path = sorter(keys, True)
        rows = []
        for i in group:
            row = [x[i]-high]+[x[j] for j in coordinates(i)[1:]]
            rows.append([relay(y, width) for y in row])
        for i, j, h in path:
            bit = h-(h-width).pos()
            for k in range(5):
                step = relay(rows[i][k]-rows[j][k], 2*bit)
                rows[i][k] = rows[i][k]-step
                rows[j][k] = rows[j][k]+step
        t = [x[j] for j in table(group[0])]
        start = len(self.tape)
        J = 2*norm(x[j] for i in group for j in coordinates(i)[1:])+norm(t)
        self.silent.update(hinges(self.tape, start))
        best = top(self.value(row, t) for row in rows[:2])
        return high+smaller(best.pos(), (width-spread-J).pos()), width-spread-2*J

    def private(self):
        pairs = [self.selected(group) for group in PAYLOADS]
        self.lower = top(self.x[:2]+[a for a, _ in pairs])
        self.test = smaller(*[s for _, s in pairs])
        return self.lower + (self.original(self.x)-self.lower-self.test.pos()).pos()

    def candidate(self, y):
        x, H, H0 = self.x, self.H, self.H0
        start = len(self.tape)
        t = [(Q(1, 2)*H-absolute(y-(j+1)*H)).pos() for j in range(W)]
        b = [smaller(H, 4*v) for v in t]
        charge = [(v-Q(3, 8)*H).pos() for v in t]
        p = top(t)-Q(1, 4)*H
        cap = -K*H+24*K*p.pos()
        flags = [smaller(v, H0) for v in b]
        self.silent.update(hinges(self.tape, start))
        self.flags.append(b)
        records, masks = [], []
        for i in range(W):
            values, sites = [], set()
            for j in coordinates(i):
                value, both = mask(x[j], flags[i], H0)
                values.append(value)
                sites.update(both)
            records.append(values)
            masks.append(sites)
        self.private_sites.append(masks)
        g = records[0][0]+records[1][0]
        for group in PAYLOADS:
            combined = [sum(ws, 0*H) for ws in zip(*(records[i] for i in group))]
            v = self.value(combined, [x[j] for j in table(group[0])])
            g = g+mask(v, K*total(b, group), K*H)[0]
        return smaller(g, cap), charge

    def four(self):
        x = self.x
        start = len(self.tape)
        self.H0 = norm(x[:-L])
        self.H = larger(self.H0, norm(x[-L:]))
        self.silent.update(hinges(self.tape, start))
        base = self.original(x)
        candidates = []
        for sign in (1, -1):
            offsets = [a+(sign*(i+1)*EPS)*self.H for i, a in enumerate(x[:W])]
            shift = self.original(offsets+x[W:])
            y = (sign/EPS)*(shift-base)
            candidates.append(self.candidate(y))
        (a, d), (b, f) = candidates
        paid = [x[i]-d[i]-f[i] for i in range(W)]
        self.last = self.original(paid+x[W:])
        return top([self.last, a, b])

    def __init__(self, four):
        self.tape, self.calls, self.flags, self.private_sites = [], [], [], []
        self.silent, self.trees = set(), set()
        self.x = [Wire(self.tape, 'x', i) for i in range(N)]
        self.out = self.four() if four else self.private()
        self.gaps = hinges(self.tape)


def contests():
    # Every set of two selected modes per payload. Every positive cell in
    # each record. All lengths may also tie at once.
    for a, b in product(*(combinations(g, 2) for g in PAYLOADS)):
        for i, (j, k) in product(a+b, product(range(2), repeat=2)):
            x = [-80, -80]+[-512]*6+[26]*24+[1, 3, -1, 2, 1, -4, -2, 3]
            for v in a+b:
                x[v] = 0
            x[i] = 40
            idx = coordinates(i)
            x[idx[1+j]] = x[idx[3+k]] = 50
            yield x
        yield [-80, -80]+[0 if i in a+b else -512 for i in range(2, 8)]+[28]*24+[2]*L


def tests():
    yield from contests()
    # Opposite payloads. The downward reading is 5/8 of a unit
    # beyond the losing mode, exposing a genuine mixed slope.
    yield [-256, -120, 0, -90, -90, Q(5, 8), -90, -90]+[28]*24+[2]*L
    for i, j in combinations(range(2, 8), 2):
        for gap in (0, 1, -1, Q(3, 4), Q(5, 8)):
            # The two winners can be in separate payloads. All four
            # positive cells tie within each mode at these prices.
            x = [-256, -120]+[-90]*6+[28]*24+[2]*L
            x[i], x[j] = 0, gap
            yield x
    for i in range(2):
        x = [-40]*W+[20]*24+[3]*L
        x[i] = 100
        yield x
    yield [0]*N
    yield [0]*(N-L)+[3]*L
    yield [0]*W+[10]*24+[5]*L
    rng = Random(508)
    for m in (1, 95):
        for _ in range(75):
            yield [rng.randint(-m, m) for _ in range(N)]


def failure():
    x = [-256, -120, 0, Q(1, 8), 0, -80, -80, -80]+[20]*24+[1]*L
    return x


def exposed(g, bits):
    cols = set()
    for j in range(N-L, N):
        der = forward(g.tape, [int(i == j) for i in range(N)], bits)
        cols.update(k for k, idx in g.gaps.items() if der[idx])
    return max(sum(bool(ss & cols) for ss in site) for site in g.private_sites)


def check(four):
    g = Model(four)
    rows, refs = [], []
    bad, fractional, max_hit = 0, 0, 0
    for z, x in enumerate([failure()]+list(tests())):
        vals, bits, ray, grad, q, w = run(g.tape, x, g.out, g.gaps, 731+z)
        modes = truth(x, ray)
        best, _, v = modes[0]
        assert vals[g.out.key] == best
        assert [grad.get(i, 0) for i in range(N)] == [int(i in v) for i in range(N)]
        if four:
            H = vals[g.H.key]
            eligible = vals[g.H0.key] > 0 and modes[2][0] <= best-ETA*H
            if z == 0:
                assert vals[g.last.key] == best and g.calls[-1].intersection(q.keys() | w.keys())
            if eligible:
                assert vals[g.last.key] < best
            if any(0 < vals[f.key] < H for b in g.flags for f in b):
                fractional += 1
                if fractional <= 2:
                    refs.append(bits)
        else:
            assert vals[g.lower.key] <= best
            eligible = vals[g.test.key] > 0
            if eligible:
                assert vals[g.lower.key] == best
            bad += int(vals[g.lower.key] < best)
        if eligible:
            assert not (g.silent.intersection(q) or g.silent.intersection(w))
            rows.append((grad, q, w))
        if z in (0, 1, 21, 95, 153, 157, 208, 218, 224, 271, 315):
            refs.append(bits)
    all_ranks, _ = zrank(g.tape, g.gaps, rows, refs, N, L)
    if four:
        max_hit = max(exposed(g, bits) for bits in refs)
        assert fractional > 0 and max_hit == 1
        print('four calls, fractional inputs', fractional, 'max exposed modes', max_hit)
    else:
        inner, _ = zrank(g.tape, g.gaps, rows, refs, N, L, g.trees)
        assert inner == (12, 12) and bad > 0
        print('private, inner', inner, 'off-domain strict losses', bad)
    print(len(g.gaps), 'hinges,', z+1, 'values and gradients,', len(rows),
          'covered,', len(refs), 'references, ranks', all_ranks)


if __name__ == '__main__':
    check(False)
    check(True)
