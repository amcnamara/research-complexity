"""Exact geometric tests for the fixed forest and its one-separator variant.

The four prescribed walls and terminal comparisons are fixed in this file.
A cell is keyed by the subset of the five row types that it retains.
No search over words, prices or graph designs.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

M = 4
P = 8 * M**2
SIZE = 6
A = 2**(SIZE + 1) * (24 + 12*M*M)
T = 2*M*A
V = tuple(2**((SIZE+2)*(3-i)) for i in range(4))
UNIT = [tuple(int(i == j) for j in range(4)) for i in range(4)]
TARGET = UNIT[1]  # k=2 version, H_{1} = -1
MASK = (1 << (M+1))-1


def combine(rows, weights):
    return tuple(sum(c*x for c, x in zip(weights, xs, strict=True))
                 for xs in zip(*rows, strict=True))


def polygon(m, j):
    return 6*j-3*(m+1), 6*j*j-(m+1)*(2*m+1)


def base(m, i):
    return 6*i*i-6*(m+1)*i+(m+1)*(2*m+1)-3


def flag(i):
    # ell_i = beta * L_i - L_i(v) * a, including the factor T.
    row = (0, base(M, i), -2*i, 1)
    dot = sum(x*y for x, y in zip(row, V, strict=True))
    return combine([row, UNIT[0]], [V[0]*T, -dot*T])


class Fixture:
    def __init__(self, shared, partial=False):
        self.gates = []
        self.maxima = []
        self.hub = None
        self.shared = shared
        self.flags = {}
        self.terminals = []
        for shift in range(1, M+2):
            self.shift = shift
            self.coeffs = [flag(i) for i in (
                [shift] if shift <= M else range(1, M+1))]
            self.offset = tuple(sum(max(-c if shift <= M else c, 0) for c in cs)
                                for cs in zip(*self.coeffs, strict=True))
            # The four old maxima compare the height with 0, x, y, x+y+h.
            for right in [(), (1,), (2,), (1, 2, 3)][:3 if partial else 4]:
                lhs = self.add(self.raw(0), self.linear(self.offset, sum(V[i] for i in right)))
                rhs = self.add(self.total(self.raw(i) for i in right),
                               self.linear(self.offset, V[0]))
                self.terminals.append(self.maximum(lhs, rhs))

    def add(self, l, r):
        if not l or not r:
            return l or r
        self.gates.append(("+", l, r))
        return len(self.gates) + 4

    def maximum(self, l, r):
        self.gates.append(("M", l, r))
        self.maxima.append(len(self.gates) + 4)
        return self.maxima[-1]

    def total(self, seq):
        s = 0
        for node in seq:
            s = self.add(s, node)
        return s

    def linear(self, coeffs, factor=1):
        s = 0
        for index, c in enumerate(coeffs, start=1):
            assert c >= 0 and factor >= 0
            term = 0
            for bit in bin(c*factor)[2:]:
                term = self.add(term, term)
                if bit == "1":
                    term = self.add(term, index)
            s = self.add(s, term)
        return s

    def gate_flag(self, index, coeffs, coord):
        # Only the first height occurrence of two disjoint copies is joined.
        share = (self.shared and index == 1 and coord == 0 and
                 self.shift in (1, M+1) and len(self.terminals) in (0, 4*M))
        if share and self.hub is not None:
            return self.hub
        left = self.linear([max(0, a) for a in coeffs])
        right = self.linear([max(0, -a) for a in coeffs])
        gate = self.maximum(left, right)
        self.flags[gate] = index
        if share:
            self.hub = gate
        return gate

    def raw(self, coord):
        z = self.total(self.gate_flag(self.shift if self.shift <= M else i, c, coord)
                       for i, c in enumerate(self.coeffs, start=1))
        for _ in range(V[coord].bit_length()-1):
            z = self.add(z, z)
        return self.add(coord+1, z)

    def forest(self):
        # Process the actual undirected internal edges, suppressing repeats.
        parent = list(range(len(self.gates)+5))
        degree = Counter()

        def root(j):
            while parent[j] != j:
                parent[j] = parent[parent[j]]
                j = parent[j]
            return j

        for g, (_, l, r) in enumerate(self.gates, start=5):
            for h in {l, r} - set(range(5)):
                a, b = root(g), root(h)
                assert a != b, "internal cycle"
                parent[a] = b
                degree[h] += 1
        assert {i for i, d in degree.items() if d > 1} == (
            {self.hub} if self.shared else set())
        return len({root(i) for i in range(5, len(parent))})

    def row(self, w):
        assert all(w[0] > rhs for rhs in (0, w[1], w[2], sum(w[1:])))
        out = [0, *w]
        choices = {}
        for g, (op, l, r) in enumerate(self.gates, start=5):
            if op == "+":
                out.append(out[l] + out[r])
            else:
                assert out[l] != out[r]  # strict chamber
                choices[g] = int(out[r] > out[l])
                out.append(max(out[l], out[r]))
        assert all(choices[t] == 0 for t in self.terminals)
        return out, choices

    def wall(self, w, demand_strict=False):
        # Values and two one-sided height slopes at a prescribed contact.
        out = [(0, 0, 0), (w[0], 1, 1)] + [(x, 0, 0) for x in w[1:]]
        bends = []
        for g, (op, l, r) in enumerate(self.gates, start=5):
            a, b = out[l], out[r]
            if op == "+":
                z = tuple(x+y for x, y in zip(a, b, strict=True))
            elif a[0] == b[0]:
                assert not demand_strict
                z = a[0], min(a[1], b[1]), max(a[2], b[2])
            else:
                z = a if a[0] > b[0] else b
            if op == "M" and z[2] > z[1]:
                bends.append(g)
            out.append(z)
        return bends


def chamber_rows(graph):
    center, farther = [graph.row(combine([TARGET, V], [1, a*A]))
                       for a in (M*P, 2*M*P+M)]
    assert center[1] == farther[1]
    ordinary = []
    for j in range(1, M+1):
        x, y = polygon(M, j)
        w = combine([TARGET, V, UNIT[2], UNIT[3]], [1, A, x, y])
        out, choices = graph.row(w)
        assert {g for g in graph.maxima if choices[g] != center[1][g]} == {
            g for g in graph.flags if graph.flags[g] == j}
        ordinary.append((out, choices))
    masks = {}
    for g in graph.maxima:
        left = sum(1 << j for j, (_, choices) in enumerate([center, *ordinary])
                   if choices[g] == 0)
        masks[g] = left, MASK ^ left
    return masks, center[0], farther[0], [out for out, _ in ordinary]


def counts(masks, q):
    # Include no choice, left or right for each distinct physical maximum.
    cells = Counter({(0, MASK): 1})
    for left, right in masks.values():
        updates = Counter()
        for (level, mask), count in cells.items():
            if level < q:
                updates[level+1, mask & left] += count
                updates[level+1, mask & right] += count
        cells.update(updates)
    assert sum(cells.values()) == sum(comb(len(masks), i) * 2**i for i in range(q+1))
    return cells


def table(graph, sharp):
    masks, center, farther, ordinary = chamber_rows(graph)
    if sharp:
        q = M-1
        formal = combine([center, farther], [2, -1])
        assert formal[1:5] == combine([TARGET, V], [1, -M*A])
        vectors = [formal, *ordinary]
        den = M+1
    else:
        q = M-2
        vectors = [tuple(-x for x in center)] + [tuple(P*x for x in z) for z in ordinary]
        den = M*P-1
    cells = counts(masks, q)
    used = {mask for _, mask in cells}

    def moment(mask):
        return combine(vectors, [(mask >> j) & 1 for j in range(M+1)])

    def test(mask, z):
        # Test both slot inequalities at ALL gates. Test equality whenever
        # the whole retained row set prescribes that slot, even if omitted.
        assert z[0] == 0
        for g, (op, l, r) in enumerate(graph.gates, start=5):
            if op == "+":
                assert z[g] == z[l]+z[r]
            else:
                for h, opp in zip([l, r], reversed(masks[g]), strict=True):
                    if z[g] < z[h]:
                        return False
                    if mask & opp == 0:
                        assert z[g] == z[h]
        return True

    if sharp:
        # No single group containing a pair of records can certify H_{1}.
        for i, j in combinations(range(M+1), 2):
            z = moment(1 | (1 << j))
            assert z[1]-z[2] < 0
            assert test((1 << i) | (1 << j), z)

    tab = {mask: moment(mask) for mask in used}
    assert tab[MASK][1:5] == tuple(den*x for x in TARGET)
    assert tab[0] == (0,)*len(center)
    for mask in used:
        assert test(mask, tab[mask])
        if mask & 1:
            assert mask.bit_count() >= M+1-q
    for mask in {mask for level, mask in cells if level < q}:
        for left, right in set(masks.values()):
            a, b = mask & left, mask & right
            # Uniform masses have denominator M+1 throughout.
            assert mask.bit_count() == a.bit_count()+b.bit_count()
            assert tab[mask] == combine([tab[a], tab[b]], [1, 1])
    # An actual all-positive prefix one level further invalidates this table.
    prefix = MASK
    for index in range(1, q+2):
        gate = next(g for g, i in graph.flags.items() if i == index)
        prefix &= masks[gate][0]
    assert not test(prefix, moment(prefix))
    print(f"  q={q} prescriptions={sum(cells.values())} masks={len(used)} "
          f"next_prefix_fails=True")


def balanced():
    # n = k = 8, r = 2, t = 1, C = 32. Fixed row and column measures.
    cols = list(map(frozenset, combinations(range(8), 4)))
    pairs = list(combinations(range(8), 2))
    rows = {b: (4, *(3*int(i in b) for i in range(8)),
                *(-2*int(i in b and j in b) for i, j in pairs)) for b in cols}

    def forms(w):
        return (sum(w[1:9]), *(2*w[1+i] + sum(w[9+j] for j, ij in enumerate(pairs)
                                              if i in ij) for i in range(3)))

    for i in range(2):
        a = 9 + pairs.index((i, 3))
        assert forms(tuple(int(j == a) for j in range(37))) == (
            0, int(i == 0), int(i == 1), 0)
    for x in cols:
        weights = {2: Fraction(33, 32*36), 1: Fraction(-1, 32*16)}
        coeffs = [weights.get(len(b & x), 0) for b in cols]
        assert sum(coeffs) == 1
        w = combine(list(rows.values()), coeffs)
        assert forms(w) == (12, 0, 0, 0)
        assert sum(map(abs, w)) <= 8*9*12
        gap = (w[0] - sum(w[i+1] for i in x)
               - sum(w[9+j] for j, (u, v) in enumerate(pairs) if u in x and v in x))
        assert gap == Fraction(-1, 32)
    print(f"balanced columns={len(cols)} gap={gap}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    walls = [(0, -2, -5, 1), (3, 3, -2, 0), (3, -2, 3, 0), (6, 1, 2, 3)]
    for shared in (True, False):
        graph = Fixture(shared)
        assert graph.forest() == len(graph.terminals)-int(shared)
        for w in walls:
            assert set(graph.wall(w)) & set(graph.terminals)
        print(f"shared={shared} gates={len(graph.gates)} maxima={len(graph.maxima)}")
        for sharp in (False, True):
            table(graph, sharp)
    control = Fixture(False, partial=True)
    assert not control.wall(walls[-1], demand_strict=True)
    print("partial misses last wall")
    balanced()
