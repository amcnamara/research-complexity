"""Exact small signed graphs for (9), (12) and (13)-(18).

Use the affine tape and exact rank from the pinned parent. The mixed
coordinates are the last L entries of the length chart. No item variables.
Run with python3 -B. Nothing here tests the full correlation support.
"""

import sys
from fractions import Fraction as Q
from functools import reduce
from itertools import product
from pathlib import Path
from random import Random

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'consistent-lengths'))
from replay import Wire, forward, larger, rank, smaller, switches, top
from reference import CENTERS, clip, norm, optimum, words

E, M, P = 2, 2, 2
L = P*P*E
PRIVATE = 2 + M + 2*M*E*P
D = PRIVATE + L
B = 4**D
ETA = Q(1, 16)
THETA = ETA/(8*B)
HIGH = 256
AXES = list(product(range(P), repeat=2))


def side(k, e, a):
    s = 2+M+((k*E+e)*2+a)*P
    return range(s, s+P)


def mixed(e, i, j):
    return PRIVATE + (e*P+i)*P+j


def pair(k, e, i, j):
    row = [] if i < 0 else [side(k, e, 0)[i]]
    col = [] if j < 0 else [side(k, e, 1)[j]]
    return row + col + ([mixed(e, i, j)] if i >= 0 and j >= 0 else [])


def tuples():
    yield [0]
    yield [1]
    for k in range(M):
        for path in product(range(-1, P), repeat=2*E):
            yield [2+k]+sum((pair(k, e, *path[2*e:2*e+2]) for e in range(E)), [])


ALL = list(tuples())


def score(w, v):
    return sum((w[j] for j in v), 0*w[0])


def absolute(x):
    return larger(x, -1*x)


def hinges(tape, start=0):
    return {g: i for g, (op, i, _) in enumerate(tape) if op == 'h' and g >= start}


class Redesign:
    """Two orders of each max with a shared list of scores and loads 2 and -1."""

    def original(self, w):
        start = len(self.tape)

        def both(items):
            terms = list(items)
            return 2*top(terms) - top(reversed(terms))

        modes = w[:2]
        for k in range(M):
            value = w[2+k]
            for e in range(E):
                value = value + both(score(w, pair(k, e, i, j)) for i, j in
                                     product(range(-1, P), repeat=2))
            modes.append(value)
        result = both(modes)
        self.copies.update(hinges(self.tape, start))
        return result

    def shifted(self, t):
        return self.original([x + (t*4**j)*self.H for j, x in enumerate(self.x)])

    def decode(self, y):
        start = len(self.tape)
        H, H0 = self.H, self.H0
        strict = [H0]
        flags = [None]*D
        for j in reversed(range(D)):
            a = 4**j
            A = a*H
            flags[j] = smaller(H, (Q(4, a)*(y-Q(1, 2)*A)).pos())
            strict.append(larger(Q(3, 8)*A-y, y-Q(7, 8)*A))
            y = (y - 16*(y-Q(3, 8)*A).pos() + 15*(y-Q(2, 5)*A).pos()
                 - Q(5, 3)*(y-Q(4, 5)*A).pos() + Q(8, 3)*(y-Q(7, 8)*A).pos())
        masks = []
        total = 0*H
        for j, x in enumerate(self.x):
            U = Q(1, 2)*H0 if j < PRIVATE else H
            b = smaller(flags[j], U) if j < PRIVATE else flags[j]
            v = 4*(2*b-U)
            left, right = (x+v).pos(), v.pos()
            masks.append((left.key, right.key))
            total = total + left-right
        self.masks.append(masks)
        strict = reduce(smaller, strict)
        self.silent.update(hinges(self.tape, start).keys() - set(sum(masks, ())))
        return total, flags, strict

    def correct(self, z, g, test):
        self.tests.append(test)
        slack = test.pos()
        return z + slack + (z-g-slack).pos() - (z-g+slack).pos()

    def legal(self, t):
        half = Q(1, 2)*self.H
        slacks = [half-absolute(t[0]+t[1]),
                  half-absolute(t[2]+t[3]-self.H)]
        for e, a, i in product(range(E), range(2), range(P)):
            for k in range(M):
                if not i:
                    slacks.append(half-absolute(score(t, side(k, e, a))-t[2+k]))
            row = [mixed(e, u, v) for u, v in AXES if (u, v)[a] == i]
            target = [side(k, e, a)[i] for k in range(M)]
            slacks.append(half-absolute(score(t, row)-score(t, target)))
        return slacks

    def cover(self, z):
        a, b, sa = self.decode((1/THETA)*(self.shifted(2*THETA)-self.shifted(THETA)))
        c, d, sc = self.decode((1/THETA)*(self.shifted(-THETA)-self.shifted(-2*THETA)))
        g = larger(a, c)
        start = len(self.tape)
        diff = [absolute(x-y) for x, y in zip(b, d)]
        count = sum((top(diff[mixed(e, i, j)] for i, j in AXES)
                     for e in range(E)), 0*self.H)
        different = diff[2]-Q(1, 2)*self.H
        one = Q(1, 2)*self.H-absolute(count-self.H)
        checks = [sa, sc, larger(different, one)] + self.legal(b) + self.legal(d)
        u = [larger(x, y) for x, y in zip(b, d)]
        pi = [0*self.H]*2 + [4*E*self.H-x for x in u[2:2+M]]
        pi += [-2*x for x in u[2+M:PRIVATE]]
        pi += [2*(self.H-x) for x in u[PRIVATE:]]
        verify = self.original([x + (ETA/(16*(E+1)))*y for x, y in zip(self.x, pi)])
        test = reduce(smaller, checks+[g-verify])
        self.silent.update(hinges(self.tape, start))
        return self.correct(z, g, test)

    def __init__(self, close):
        self.tape, self.tests, self.masks = [], [], []
        self.copies, self.silent = set(), set()
        self.x = [Wire(self.tape, 'x', j) for j in range(D)]
        self.H0 = norm(self.x[:PRIVATE])
        self.H = larger(self.H0, norm(self.x[PRIVATE:]))
        self.silent.update(hinges(self.tape))
        self.s = THETA/(16*B) if close else THETA
        z = self.original(self.x)
        lo, hi = self.shifted(-self.s), self.shifted(self.s)
        m, p = (1/self.s)*(z-lo), (1/self.s)*(hi-z)
        self.middle = Q(1, 2)*(p+m)
        g, _, _ = self.decode(self.middle)
        test = smaller(self.H0, Q(1, 32)*self.H-(p-m))
        out = self.correct(z, g, test)
        self.out = self.cover(out) if close else out
        self.gaps = hinges(self.tape)
        self.silent.update(self.copies)
        assert len(self.copies) == (8 if close else 3)*(M*E*16+6)


def run(tape, x, out, gaps, seed):
    """Common one-sided direction at ties. Use slot zero if still tied."""
    vals = forward(tape, x)
    rng = Random(seed)
    ray = [rng.getrandbits(112)-2**111 for _ in x]
    tangents = []
    bits = {}
    for g, (op, i, j) in enumerate(tape):
        if op == 'x':
            r = ray[i]
        elif op == '+':
            r = tangents[i]+tangents[j]
        elif op == '-':
            r = tangents[i]-tangents[j]
        elif op == '*':
            r = tangents[i]*j
        else:
            assert op == 'h'
            bits[g] = int((vals[i], tangents[i]) > (0, 0))
            r = tangents[i]*bits[g]
        tangents.append(r)
    # Read both possible reference columns. Their difference is the net
    # adjoint, including loads on unchanged slots that never appear in Z.
    signs = [v or r for v, r in zip(vals, tangents)]
    q, grad = switches(tape, signs, out, dict.fromkeys(gaps, 0))
    w, grad1 = switches(tape, signs, out, dict.fromkeys(gaps, 1))
    assert grad == grad1
    return vals, bits, ray, grad, q, w


def zrank(tape, gaps, rows, baselines, n, l, keep=None, masks=()):
    ranks, exposures = [], []
    for bits in baselines:
        slopes = []
        for j in range(n-l, n):
            derivative = forward(tape, [int(i == j) for i in range(n)], bits)
            slopes.append({g: derivative[i] for g, i in gaps.items() if derivative[i]})
        labels = set().union(*slopes)
        for decoder in masks:
            hits = sum(bool(labels.intersection(pair)) for pair in decoder[:n-l])
            assert hits <= 1
            exposures.append(hits)
        zrows = []
        for grad, q, w in rows:
            z = {g: v for slot, a in enumerate((q, w)) for g, v in a.items()
                 if bits[g] == slot and g in labels}
            for j, slope in enumerate(slopes, n-l):
                # Compare to the first probe. This spans all probe differences.
                change = sum(v*slope.get(g, 0) for g, v in z.items())
                if not zrows:
                    if j == n-l:
                        first = {}
                    first[j] = change - grad.get(j, 0)
                assert change - grad.get(j, 0) == first[j]
            zrows.append(z)
        live = set().union(*zrows)
        if keep is not None:
            live &= keep
        ranks.append(rank([[row.get(g, 0)-zrows[0].get(g, 0) for g in sorted(live)]
                           for row in zrows[1:]]))
    return (min(ranks), max(ranks)), max(exposures, default=0)


def dense(a, b, gap):
    """Two modes. Both private sides have two positive lengths in each pair."""
    x = [-HIGH, -119, 0, 0] + [68]*(PRIVATE-4) + [2, -3, 5, 1, -6, 4, 3, -1]
    paths = []
    for k, path in enumerate((a, b)):
        v = [2+k]
        for e, (i, j) in enumerate(path):
            x[side(k, e, 0)[i]] = x[side(k, e, 1)[j]] = 100
            v += pair(k, e, i, j)
        x[2+k] = 400-score(x, v)-k*gap
        paths.append(v)
    return x, [sum(4**j for j in v) for v in paths]


def probes(close):
    for a in product(AXES, repeat=E):
        b = tuple((1-i, 1-j) for i, j in a)
        for gap in ([32, -32, 0, HIGH*THETA/4, -HIGH*THETA/4] if close else [32, -32]):
            yield dense(a, b, gap)[0]
    if not close:
        for k in range(2):
            x = [0]*D
            x[k] = HIGH
            yield x
        yield [-80, -100, HIGH, -30]+[-100]*(PRIVATE-4) + [0]*L
    else:
        for e, a in product(range(E), range(2)):
            for gap in [0, HIGH*THETA/4, -HIGH*THETA/4]:
                x, _ = dense([(0, 0)]*E, [(1, 1)]*E, 64)
                i, j = ((1, 0), (0, 1))[a]
                x[side(0, e, a)[1]] = 100+x[mixed(e, 0, 0)]-x[mixed(e, i, j)]-gap
                yield x


def ambiguous(graph):
    """Choose a midpoint just inside the transition of the lowest private digit."""
    a, b = [(0, 0)]*E, [(1, 1)]*E
    _, (lo, hi) = dense(a, b, 0)
    assert hi > lo and lo % 4 == 0
    x, _ = dense(a, b, (hi-lo-Q(9, 8))*graph.s*HIGH)
    return x, HIGH*(lo+Q(9, 16))


def check(close):
    g = Redesign(close)
    x, target = ambiguous(g)
    eligible = list(probes(close))
    adverse = [[0]*D, [0]*PRIVATE+[32]*L, [0]*4+[10]*(PRIVATE-4)+[1]*L]
    rng = Random(193)
    adverse += [[rng.randint(-m, m) for _ in range(D)] for m in (1, 500) for _ in range(50)]
    rows, refs, activation = [], [], set()
    for z, point in enumerate([x]+eligible+adverse):
        vals, bits, ray, grad, q, w = run(g.tape, point, g.out, g.gaps, 203+z)
        result = sorted(((score(point, v), score(ray, v), v) for v in ALL), reverse=True)
        best, _, winner = result[0]
        assert vals[g.out.key] == best
        assert [grad.get(j, 0) for j in range(D)] == [int(j in winner) for j in range(D)]
        if z == 0:
            assert vals[g.middle.key] == target
        if 1 <= z <= len(eligible):
            threshold = best-ETA*max(map(abs, point))
            assert result[1+int(close)][0] <= threshold < best
            if close:
                assert all(len(v) == 1+3*E for t, _, v in result if t > threshold)
            active = tuple(vals[t.key] > 0 for t in g.tests)
            activation.add(active)
            assert any(active)
            assert not (g.silent.intersection(q) or g.silent.intersection(w))
            rows.append((grad, q, w))
        if z <= 5 or len(eligible) < z <= len(eligible)+6:
            refs.append(bits)
    if close:
        assert (False, True) in activation and (True, False) in activation
    bounds, exposed = zrank(g.tape, g.gaps, rows, refs, D, L, masks=g.masks)
    assert exposed == 1 and bounds[1] <= (3*(L+2)+7 if close else L+1)
    print('wall' if close else 'isolated', len(g.gaps), 'hinges,', len(g.copies),
          'in copies,', 1+len(eligible)+len(adverse), 'values and gradients,',
          len(eligible), 'covered,', len(refs), 'references, rank range', bounds,
          'max exposed private digits per decoder', exposed)


def clipped():
    """Direct positive trees after simultaneous clipping about three centers."""
    tape = []
    x = [Wire(tape, 'x', i) for i in range(16)]
    a, c = x[:12], x[12:]
    rho, correction, table = a[0].pos(), 0*a[0], c[:]
    sites = []
    for center in CENTERS:
        _, winner, margin = optimum(center)
        assert margin > 500
        residuals = [w-v*rho for w, v in zip(c, center[12:])]
        u = -500*rho+30*norm(w-v*rho for w, v in zip(a, center[:12]))
        h = (u+32*norm(residuals)).pos()
        slots, local = clip(residuals, h)
        sites.extend(slots)
        for j in range(4):
            table[j] = table[j]+(local[j]-residuals[j])
            if j == winner:
                correction = correction-(local[j]-residuals[j])
    scores = list(words(a, table))
    modes, keep = a[:2], set()
    for k in range(2):
        group = scores[2+9*k:2+9*(k+1)]
        border = top(s for s, cell in group if cell is None)
        start = len(tape)
        interior = top(s for s, cell in group if cell is not None)
        keep.update(hinges(tape, start))
        modes.append(larger(border, interior))
    out = top(modes)+correction
    gaps = hinges(tape)
    refs, rows = [], []
    for k, (i, j) in product(range(2), AXES):
        price = [1, -40, 0, 0]+[60]*8+[4, -5, 2, 1]
        for t in range(2):
            r, s = (i, j) if k == t else (1-i, 1-j)
            price[4+4*t+r] = price[6+4*t+s] = 90
            price[2+t] = -price[12+2*r+s]+int(t == k)
        vals, bits, _, grad, q, w = run(tape, price, out, gaps, 819+k)
        assert vals[out.key] == 181
        assert all(bits[g] and not bits[h] for g, h in sites)
        rows.append((grad, q, w))
        refs.append(bits)
    direct, _ = zrank(tape, gaps, rows, refs, 16, 4, keep)
    centers = [run(tape, p, out, gaps, 77)[1] for p in CENTERS]
    hidden, _ = zrank(tape, gaps, rows, centers, 16, 4, keep)
    assert hidden == (0, 0) and direct == (6, 6)
    print('clipping, internal positive tree ranks at centers', hidden,
          'and at wall neighbors', direct)


if __name__ == '__main__':
    clipped()
    check(False)
    check(True)
