"""Deterministic exact checks for (3)–(12) and (14)–(15), standard library only.

This file evaluates the fixed small product of tetrahedra in the parent.
Indices 0..27 are raw prices. Every further index is one physical maximum.
"""

from fractions import Fraction as Q
from functools import lru_cache, reduce
from itertools import product
from math import lcm, prod
from random import Random


class Form(dict):
    """Sparse linear combination of earlier signals."""

    def __add__(self, other):
        out = Form(self)
        for g, c in other.items():
            out[g] = out.get(g, 0) + c
            if not out[g]:
                del out[g]
        return out

    def __rmul__(self, c):
        return Form({g: a*c for g, a in self.items() if a*c})

    def __sub__(self, other):
        return self + (-1)*other

    def at(self, values):
        return sum(c * values[g] for g, c in self.items())

    def apply(self, mapping):
        return total(c * mapping(g) for g, c in self.items())


def unit(i):
    return Form({i: 1})


def total(rows):
    return sum(rows, Form())


X = range(4)
A = range(4, 10)
C = range(10, 16)
Z = range(16, 28)
RAW = range(28)
ADDR = tuple((i, j) for i in range(3) for j in range(-1, 3))
FLAG = [p for p in ADDR if p[1] >= 0]
z = dict(zip(ADDR, Z))
P = 128 * 512
x0 = [1, 7, 49, 343]
reference = (0b100101, 0b101110)


def local(p, h):
    i, j = p
    return A[2*i + h//2], C[2*j + h%2]


def bit(w, g):
    return ((w[0] >> (g-4)) if g in A else (w[1] >> (g-10))) & 1


def entry(w, p, h):
    a, b = local(p, h)
    return bit(w, a) * bit(w, b)


def compensation(w, p):
    return total(entry(w, p, h) * unit(h) for h in X)


def prices(w):
    raw = x0 + [(2*bit(w, g)-1)*(P//2) for g in (*A, *C)]
    for i, j in ADDR:
        value = P - P * sum(bit(w, g) for g in A[2*i:2*i+2])
        if j >= 0:
            value -= P * sum(bit(w, g) for g in C[2*j:2*j+2])
            value -= compensation(w, (i, j)).at(x0)
        raw.append(value)
    return raw


def gradient(w, p):
    i, j = p
    row = unit(z[p]) + total(2*bit(w, g)*unit(g) for g in A[2*i:2*i+2])
    if j >= 0:
        row += total(2*bit(w, g)*unit(g) for g in C[2*j:2*j+2])
        row += compensation(w, p)
    return row


class Graph:
    def __init__(self):
        self.gaps = {}
        self.scale = {}

    def pos(self, gap):
        g = len(RAW) + len(self.gaps)
        a = lcm(1, *(c.denominator for c in gap.values()))
        self.gaps[g] = Form({i: int(a*c) for i, c in gap.items()})
        self.scale[g] = a
        return unit(g) if a == 1 else Q(1, a)*unit(g)

    def high(self, f, g):
        return g + self.pos(f-g)

    def low(self, f, g):
        return f - self.pos(f-g)

    def absolute(self, f):
        return self.high(f, (-1)*f)

    def evaluate(self, raw, winner, order, forward=None):
        values = list(raw)
        signs, active = {}, {}
        axes = RAW if order > 0 else reversed(RAW)
        axes = tuple(axes)

        @lru_cache(None)
        def slope(g):
            if g in RAW:
                return unit(g)
            return self.gaps[g].apply(slope) if active[g] else Form()

        def tie(row):
            # Lexicographic perturbation starts by increasing the chosen
            # address. A tie after all raw axes is an open equality.
            if row.get(winner):
                return row[winner] > 0
            for axis in axes:
                if row.get(axis):
                    return order*row[axis] > 0
            return order > 0

        rows = {}
        for g, gap in self.gaps.items():
            value = gap.at(values)
            active[g] = value > 0 if value else tie(gap.apply(slope))
            values.append(max(value, 0))
            if forward is not None:
                signs[g] = (value > 0) - (value < 0)
                row = gap.apply(slope)
                data = Form({i: row[i] for i in X if i in row})
                for p in FLAG:
                    if z[p] in row:
                        data -= row[z[p]] * compensation(forward, p)
                assert value or not data, (g, row, data)
                if data:
                    rows[g] = Q(signs[g], self.scale[g])*data

        adj = dict(self.output)
        incoming = {}
        for g in reversed(self.gaps):
            c = adj.pop(g, 0)
            incoming[g] = self.scale[g]*c
            if c and active[g]:
                for i, a in self.gaps[g].items():
                    adj[i] = adj.get(i, 0) + c*a
        grad = Form({g: c for g, c in adj.items() if c})
        return self.output.at(values), grad, active, incoming, signs, rows


def base_graph():
    graph = Graph()
    scores = []
    for i, j in ADDR:
        p = i, j
        score = unit(z[p])
        if j < 0:
            score += 2*total(graph.pos(unit(g)) for g in A[2*i:2*i+2])
        else:
            for h in X:
                a, b = map(unit, local(p, h))
                lo = graph.high(graph.pos(a), b)
                pair = a+b+unit(h)
                # Reverse the gap orientation in alternate destinations.
                score += graph.high(lo, pair) if (i+j) % 2 else graph.high(pair, lo)
        scores.append(score)
    graph.output = reduce(graph.high, scores)
    assert len(graph.gaps) == 125
    return graph


def coeff(h, g):
    # Column-scaled Cauchy matrix.
    return prod(j+g for j in X if j != h)


def expand(base, packed):
    graph = Graph()
    level = 2*graph.absolute(unit(A[0]))
    delta = {g: Q(1, 2)*level + (1-2*bit(reference, g))*unit(g) for g in (*A, *C)}
    left = total(delta[g] for g in A)
    right = total(delta[g] for g in C)
    minus = total(delta[g] for g in A[4:])
    neutral = total(delta[g] for g in A[:2])
    R = 4*(left+right) - 2*level
    v = Q(1, 2) if packed else 1
    B = reduce(graph.high, (graph.absolute(v*unit(h)) for h in X))
    H = reduce(graph.low, [R-B, 3*level-2*left, 3*level-2*right])
    floor = graph.pos(R)
    gates = [graph.pos(v*unit(h)+R) for h in X]
    graph.data = [next(iter(y)) for y in gates]
    secondary = list(map(unit, RAW))
    for h in X:
        secondary[h] = Q(1, v)*(gates[h]-floor)
    if packed:
        Hneg = graph.low(H, 2*minus-level)
        level_abs = graph.absolute(level)

    first = list(map(unit, RAW))
    gaps = {}
    bound = [5]*len(RAW)
    graph.old = {}
    for g, row in base.gaps.items():
        gap = row.apply(first.__getitem__)
        size = sum(abs(c)*bound[i] for i, c in row.items())
        if packed:
            # kappa = 1/1024. At a marked setting the shift magnitude
            # lies in [3M P / 4, M P]. Bound the distortion over all
            # prices by 3*bound[g] times the positive part of H.
            M = 4*(size+1024)
            a = Q(g, 8*(len(RAW)+len(base.gaps)))
            gap += M*(graph.pos(H-a*level_abs)-2*graph.pos(Hneg-a*level_abs))
            size += M
        bound.append(size)
        gaps[g] = gap
        first.append(graph.pos(gap))
        graph.old[g] = next(iter(first[-1]))
    f1 = base.output.apply(first.__getitem__)
    clamp = 1+3*sum(abs(c)*bound[g] for g, c in base.output.items()) if packed else 1
    graph.tags = {}
    shift = Form()
    graph.lam = Q(1, 2**40)
    if packed:
        code = total(3*(1+g%2)*delta[g] for g in A)
        code += total((1+g%2)*delta[g] for g in C) + 18*minus + 36*neutral
        tents = []
        for sign in (1, -1):
            minimum = reduce(graph.low, (sign*gap for gap in gaps.values()))
            for h in X:
                target = 3*(1+h//2) + (1+h%2) + 18*(sign < 0)
                peak = Q(1, 3)*level - graph.absolute(code-target*level)
                tent = graph.low(peak, Q(1, 1024)*minimum)
                tents.append(tent)
                terms = total(coeff(h, g)*(first[g]-int(sign > 0)*gaps[g]) for g in gaps)
                y = graph.pos(tent-terms)
                graph.tags[sign, h] = next(iter(y))
                shift += y
        baseline = reduce(graph.high, tents+[Form(), (-1)*R])
        shift = graph.lam*(shift-baseline)
    for p in FLAG:
        row = compensation(reference, p)
        secondary[z[p]] += row-row.apply(secondary.__getitem__)+shift
    for row in base.gaps.values():
        secondary.append(graph.pos(row.apply(secondary.__getitem__)))
    f2 = base.output.apply(secondary.__getitem__)
    graph.output = graph.high(f1-clamp*graph.pos(H), graph.low(f2, f1+clamp*H))
    G = len(base.gaps)
    assert len(graph.gaps) == 1 + (6*G+11*4+6 if packed else 2*G+3*4+5)
    return graph


def change(w, a=None, b=None):
    return w[0] ^ (0 if a is None else 1 << (a-4)), w[1] ^ (0 if b is None else 1 << (b-10))


def nonsingular(rows):
    mat = [list(map(Q, row)) for row in rows]
    for i in X:
        for j in range(i, 4):
            if mat[j][i]:
                mat[i], mat[j] = mat[j], mat[i]
                break
        else:
            return False
        for j in range(i+1, 4):
            c = mat[j][i] / mat[i][i]
            mat[j] = [x-c*y for x, y in zip(mat[j], mat[i])]
    return True


def test_graph(packed):
    base = base_graph()
    graph = expand(base, packed)
    ref = prices(reference)
    (*_, signs, rows) = graph.evaluate(ref, Z[0], 1, reference)
    assert graph.evaluate(ref, Z[-1], -1, reference)[-2:] == (signs, rows)
    old = {g: i for g, i in graph.old.items() if i in rows}
    assert len(old) == 36
    # The old rows are all signed coordinate units. Each class
    # independently contains a basis for this example.
    for (sign, h), tag in graph.tags.items():
        predicted = total(coeff(h, g)*rows[i] for g, i in old.items() if signs[i] == -sign)
        assert rows[tag] == predicted
    for h, i in enumerate(graph.data):
        assert rows[i] == (-Q(1, 2) if packed else -1)*unit(h)

    special = {change(reference, a, b) for a in (None, *A) for b in (None, *C)}
    special.remove(reference)
    others = sorted(set(product(range(64), repeat=2)) - special - {reference})
    rng = Random(317)
    sample = [reference] + sorted(special) + rng.sample(others, 24)
    responses = {}
    for w in sample:
        raw = prices(w)
        for order in (1, -1):
            slots = {}
            for p in ADDR:
                chart = w if p == ADDR[0] and order == 1 else None
                val, grad, active, inc, _, _ = graph.evaluate(raw, z[p], order, chart)
                assert val == P and grad == gradient(w, p), (w, p, val, grad)
                slots[p] = Form({g: inc[g] for g in rows if inc[g] and active[g] != (signs[g] > 0)})
            for p in FLAG:
                v = slots[p] - slots[p[0], -1]
                if order < 0:
                    assert v == responses[w, p]
                else:
                    responses[w, p] = v
                target = compensation(w, p) - compensation(reference, p)
                assert (-1)*v.apply(rows.__getitem__) == target
                assert all(i in graph.data or i in graph.tags.values() or i in old.values() for i in v)
                for h, i in enumerate(graph.data):
                    assert v.get(i, 0) == ((2 if packed else 1)*target.get(h, 0) if w in special else 0)

    def calibration(p, h, readout):
        a, b = local(p, h)
        both = change(reference, a, b)
        left = change(reference, a=a)
        right = change(reference, b=b)
        return (responses[both, readout] - responses[left, readout]
                - responses[right, readout] + responses[reference, readout])

    count = 0
    for p in FLAG:
        sign = (0, 1, -1)[p[0]] if packed else 0
        table = []
        for h in X:
            s = prod(1-2*bit(reference, g) for g in local(p, h))
            expected = (s*(2 if packed else 1))*unit(graph.data[h])
            if sign:
                tagged = unit(graph.tags[sign, h])
                tagged -= total(coeff(h, g)*unit(i) for g, i in old.items() if signs[i] == -sign)
                expected += graph.lam*tagged
            # At the 36 paired settings every union containing the data
            # gates has a strictly diagonally dominant matrix, even if
            # we allow an arbitrary subset of the remaining gates.
            error = 0
            for dest in FLAG:
                response = calibration(p, h, dest)
                core = Form({i: c for i, c in response.items() if i in graph.data})
                assert (-1)*core.apply(rows.__getitem__) == (s*unit(h) if dest == p else Form())
                error += sum(abs(c*u) for i, c in (response-core).items() for u in rows[i].values())
            assert error < 1
            col = calibration(p, h, p)
            assert col == expected, (p, h, col, expected)
            assert (-1)*col.apply(rows.__getitem__) == s*unit(h)
            table.append(col)
            count += 1
        basis = graph.data
        if sign:
            basis = [next(i for i in old.values() if signs[i] == -sign and h in rows[i]) for h in X]
        assert nonsingular([[rows[i].get(h, 0) for h in X] for i in basis])
        assert nonsingular([[row.get(i, 0) for i in basis] for row in table])

    for _ in range(64):
        raw = [rng.randrange(-P, P+1) for _ in RAW]
        assert graph.evaluate(raw, Z[0], 1)[:2] == base.evaluate(raw, Z[0], 1)[:2]
    print("packed" if packed else "corner", len(graph.gaps), "maxima,",
          len(sample)*len(ADDR)*2, "incident words,", count, "calibrations, 64 other prices")


def test_motion():
    # t=q=m=8. Compute Walsh supports as masks of 128 raw bits.
    bank = 2**64-1
    blocks = [sum(1 << i for i in range(b, 128, 6)) for b in range(6)]
    for b in blocks:
        for shift in (0, 64):
            assert (((b >> shift) & bank) >> 16).bit_count() >= 3
    for j in range(64):
        for i in range(128):
            change_mask = sum(1 << k for k, block in enumerate(blocks) if block & (1 << i))
            assert 0 <= j ^ change_mask < 64 and (j ^ change_mask) != j
    supports = set()
    for a, b in product(range(8), repeat=2):
        chi = (257 << a) | (257 << (64+b))
        for j in range(64):
            mask = chi ^ sum(block for k, block in enumerate(blocks) if j & (1 << k))
            assert (mask & bank).bit_count() >= 2 and (mask >> 64).bit_count() >= 2
            supports.add(mask)
    assert len(supports) == 4096
    print("motion", len(supports), "distinct Walsh characters, 64 x 128 address changes")


if __name__ == "__main__":
    test_graph(False)
    test_graph(True)
    test_motion()
